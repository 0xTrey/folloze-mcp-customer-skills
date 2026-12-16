#!/usr/bin/env python3
"""Validate a portable demo evidence manifest or plan a guarded JSON patch offline."""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path


def sha(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def patch(base, current, desired, allowed: list[str]) -> list[dict]:
    if base != current:
        raise ValueError('Current snapshot changed; reconcile before applying')
    changes = []
    def walk(old, new, path):
        if old == new:
            return
        if isinstance(old, dict) and isinstance(new, dict):
            for key in sorted(set(old) | set(new)):
                child = path + '/' + key.replace('~', '~0').replace('/', '~1')
                if key not in old:
                    changes.append({'op': 'add', 'path': child, 'value': copy.deepcopy(new[key])})
                elif key not in new:
                    changes.append({'op': 'remove', 'path': child})
                else:
                    walk(old[key], new[key], child)
        else:
            changes.append({'op': 'replace', 'path': path, 'value': copy.deepcopy(new)})
    walk(base, desired, '')
    for change in changes:
        if not any(change['path'] == p or change['path'].startswith(p + '/') for p in allowed):
            raise ValueError('Change outside requested scope: ' + change['path'])
    return changes


def validate(data: dict, stage='plan') -> list[str]:
    if not isinstance(data, dict):
        return ['Manifest must be an object']
    out = []
    pages = data.get('pages', [])
    if not pages:
        return ['No pages supplied']
    keys, signatures = set(), {}
    for page in pages:
        key = page.get('key', '')
        def fail(message): out.append(f'{key}: {message}')
        if not key or key in keys: fail('missing or duplicate page key')
        keys.add(key)
        kind = page.get('kind')
        if kind not in {'campaign', 'account', 'event', 'industry'}: fail('unknown motion')
        if page.get('mode') not in {'html', 'native', 'hybrid', 'template'}: fail('construction mode required')
        if kind == 'industry' and page.get('demonstrates_native_personalization') and page.get('mode') != 'native': fail('native personalization cannot be an HTML picker')
        if not page.get('decision') or not page.get('primary_action'): fail('buyer decision and primary action required')
        composition = page.get('composition', {})
        fields = ('opening', 'sequence', 'proof', 'interaction', 'next_action')
        if any(not composition.get(f) for f in fields): fail('composition comparison is incomplete')
        signature = json.dumps([composition.get(f) for f in fields], sort_keys=True)
        if signature in signatures and not page.get('shared_composition_reason'): fail('sibling repeats the full composition without a reason')
        signatures[signature] = key
        revision = page.get('revision')
        if revision:
            if not revision.get('baseline_hash'): fail('accepted revision baseline missing')
            if revision.get('kind') == 'branding':
                for field in ('section_order', 'action_bindings'):
                    if field not in revision.get('before', {}) or field not in revision.get('after', {}): fail('revision comparison missing ' + field)
                    if revision.get('before', {}).get(field) != revision.get('after', {}).get(field): fail('branding revision changed ' + field)
        sources = page.get('sources', {})
        content = page.get('content', [])
        ids = set()
        for item in content:
            if not item.get('id') or item['id'] in ids: fail('missing or duplicate content ID')
            ids.add(item.get('id'))
            if item.get('source') not in sources or not item.get('takeaway') or not item.get('cover'): fail('content needs provenance, takeaway and cover')
            if item.get('reader') not in {'native', 'embedded', 'in_page_reader', 'source_briefing'}: fail('content has no on-page experience')
        if page.get('leading_item') not in ids: fail('leading content unresolved')
        for visual in page.get('visuals', []):
            if visual.get('source') not in sources or not visual.get('purpose'): fail('visual lacks source or purpose')
        for logo in page.get('logos', []):
            if logo.get('role') not in {'vendor', 'target', 'customer'} or logo.get('source') not in sources: fail('logo role/source missing')
            if logo.get('role') == 'customer' and not logo.get('relationship_source'): fail('customer logo lacks relationship evidence')
        for claim in page.get('claims', []):
            if claim.get('source') not in sources: fail('proof source unresolved')
            if claim.get('type') == 'metric' and any(not claim.get(f) for f in ('organization', 'period', 'program', 'limitation')): fail('metric attribution incomplete')
        for recipe in page.get('brand_recipes', []):
            if recipe.get('source') not in sources or not recipe.get('family'): fail('brand recipe source/family missing')
            if recipe.get('source_values') != recipe.get('implemented_values') and not recipe.get('adaptation'): fail('unexplained component adaptation')
        if kind == 'event':
            event = page.get('event', {})
            mock = event.get('presentation') == 'finished_mock_invitation'
            if mock:
                if event.get('lifecycle') != 'concept' or event.get('submits') is not False or event.get('registration_confirmation'):
                    fail('mock invitation must remain a non-submitting concept without registration confirmation')
                if not event.get('fiction_ledger') or event.get('mock_brief_source') not in sources:
                    fail('mock invitation needs internal fiction ledger and approved brief source')
                if event.get('disclosure'):
                    fail('finished mock invitation keeps fiction disclosure internal')
                if event.get('calendar_enabled'):
                    facts = event.get('facts', {})
                    for field in ('date','start','end','time_zone','venue'):
                        fact = facts.get(field, {})
                        allowed = {'confirmed'} if field == 'venue' else {'confirmed','proposed'}
                        if fact.get('status') not in allowed or fact.get('source') not in sources:
                            fail('mock calendar requires approved logistics and sourced venue')
                            break
            elif event.get('lifecycle') == 'concept' and (not event.get('disclosure') or event.get('submits') or event.get('calendar_enabled')):
                fail('concept must disclose preview and avoid submission/calendar')
            if not mock and (event.get('lifecycle') == 'registration' or event.get('calendar_enabled')):
                facts = event.get('facts', {})
                if any(facts.get(f, {}).get('status') != 'confirmed' or not facts.get(f, {}).get('source') for f in ('date','start','end','time_zone','venue')): fail('registration/calendar requires sourced confirmed logistics')
        if kind == 'account':
            argument = page.get('account_argument', {})
            if any(not argument.get(f) for f in ('context','mechanism','outcome','proof','next_step','peer_rewrite')): fail('account argument or substitution evaluation missing')
        if stage == 'review':
            qa = page.get('qa', {})
            if qa.get('artifact_hash') != page.get('artifact_hash') or not page.get('artifact_hash'): fail('QA does not match current artifact')
            for width in (1440, 390, 320):
                evidence = next((r for r in qa.get('viewports', []) if r.get('width') == width), {})
                if not evidence.get('receipt') or evidence.get('overflow') is not False: fail(f'{width}px render unverified or overflowing')
            for item in content:
                if not item.get('reader_receipt'): fail('reader unverified: ' + str(item.get('id')))
            if page.get('interaction_required') and not qa.get('interaction_receipt'): fail('interaction behavior unverified')
        state = page.get('release', {})
        for label in ('saved', 'published', 'anonymous', 'analytics'):
            if label in state and not isinstance(state[label], bool): fail(label + ' state must be boolean')
            if state.get(label) is True and not state.get(label + '_receipt'): fail(label + ' lacks its own receipt')
        if state.get('anonymous') and not state.get('published'): fail('anonymous public verification requires a published route')
        if state.get('public_url') and not state.get('published'): fail('public URL must not imply an unpublished route is live')
    return out


def inventory(data: dict) -> list[dict]:
    return [{'key': p.get('key'), 'review_url': p.get('release', {}).get('review_url'),
             'public_url': p.get('release', {}).get('public_url') if p.get('release', {}).get('published') else None,
             'saved': bool(p.get('release', {}).get('saved')), 'published': bool(p.get('release', {}).get('published')),
             'anonymous_verified': bool(p.get('release', {}).get('anonymous')),
             'analytics_verified': bool(p.get('release', {}).get('analytics'))} for p in data.get('pages', [])]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    check = sub.add_parser('validate'); check.add_argument('manifest', type=Path); check.add_argument('--stage', choices=['plan','review'], default='plan')
    inv = sub.add_parser('inventory'); inv.add_argument('manifest', type=Path)
    diff = sub.add_parser('patch'); diff.add_argument('base', type=Path); diff.add_argument('current', type=Path); diff.add_argument('desired', type=Path); diff.add_argument('--allow', action='append', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'patch':
            base,current,desired = (json.loads(p.read_text()) for p in (args.base,args.current,args.desired))
            print(json.dumps({'base_sha256':sha(base), 'patch':patch(base,current,desired,args.allow), 'applied':False},indent=2)); return 0
        data = json.loads(args.manifest.read_text()); problems = validate(data, getattr(args,'stage','plan'))
        if args.command == 'inventory' and not problems:
            print(json.dumps(inventory(data),indent=2)); return 0
        print(json.dumps({'status':'fail' if problems else 'pass','scope':'manifest_only','errors':problems},indent=2)); return bool(problems)
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(json.dumps({'status':'fail','error':str(exc)})); return 1


if __name__ == '__main__':
    raise SystemExit(main())
