"""Behavioral regressions from four demo motions. All fixtures are synthetic."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


quality = module('experience_quality', 'Skills/folloze-board-quality-core/scripts/experience_quality.py')


class ExperienceQualityTests(unittest.TestCase):
    def setUp(self):
        self.pack = json.loads((ROOT / 'Skills/folloze-board-quality-core/examples/experience-quality.json').read_text())

    def test_four_motion_plan_is_valid_but_not_a_review_receipt(self):
        self.assertEqual(quality.validate(self.pack), [])
        self.assertTrue(quality.validate(self.pack, 'review'))
        self.assertTrue(all(not r['published'] for r in quality.inventory(self.pack)))

    def test_html_picker_cannot_count_as_native(self):
        self.pack['pages'][3]['mode'] = 'html'
        self.assertIn('native personalization cannot be an HTML picker', ';'.join(quality.validate(self.pack)))

    def test_repeated_pack_layout_is_flagged(self):
        self.pack['pages'][1]['composition'] = copy.deepcopy(self.pack['pages'][0]['composition'])
        self.assertIn('sibling repeats', ';'.join(quality.validate(self.pack)))

    def test_branding_revision_protects_journey(self):
        p = self.pack['pages'][0]
        p['revision'] = {'kind':'branding', 'baseline_hash':'example', 'before':{'section_order':['a','b'],'action_bindings':{'cta':'reader'}},'after':{'section_order':['b','a'],'action_bindings':{'cta':'reader'}}}
        self.assertIn('changed section_order', ';'.join(quality.validate(self.pack)))

    def test_branding_revision_cannot_skip_comparison(self):
        self.pack['pages'][0]['revision']={'kind':'branding','baseline_hash':'example'}
        self.assertIn('comparison missing', ';'.join(quality.validate(self.pack)))

    def test_string_false_cannot_be_reported_as_published(self):
        self.pack['pages'][0]['release']['published']='false'
        self.assertIn('must be boolean', ';'.join(quality.validate(self.pack)))

    def test_content_cannot_be_an_unexplained_external_link(self):
        self.pack['pages'][0]['content'][0]['reader'] = 'new_tab'
        self.assertIn('no on-page experience', ';'.join(quality.validate(self.pack)))

    def test_prospect_logo_is_not_customer_proof(self):
        self.pack['pages'][0]['logos'][0]['role'] = 'customer'
        self.assertIn('relationship evidence', ';'.join(quality.validate(self.pack)))

    def test_metric_requires_period_program_and_owner(self):
        self.pack['pages'][0]['claims'] = [{'type':'metric','source':'approved','organization':'Customer'}]
        self.assertIn('metric attribution', ';'.join(quality.validate(self.pack)))

    def test_source_component_changes_need_explanation(self):
        del self.pack['pages'][0]['brand_recipes'][0]['adaptation']
        self.assertIn('unexplained component adaptation', ';'.join(quality.validate(self.pack)))

    def test_concept_cannot_register(self):
        self.pack['pages'][2]['event']['submits'] = True
        self.assertIn('non-submitting concept', ';'.join(quality.validate(self.pack)))

    def test_calendar_requires_confirmed_logistics(self):
        self.pack['pages'][2]['event'].pop('presentation')
        self.pack['pages'][2]['event'].update(lifecycle='interest', calendar_enabled=True)
        self.assertIn('confirmed logistics', ';'.join(quality.validate(self.pack)))

    def test_mock_calendar_accepts_approved_logistics_without_visible_disclaimer(self):
        self.assertEqual(quality.validate(self.pack), [])
        self.assertNotIn('disclosure', self.pack['pages'][2]['event'])

    def test_mock_mode_cannot_hide_registration_or_confirmation(self):
        for changed in ({'lifecycle':'registration'}, {'registration_confirmation':True}):
            with self.subTest(changed=changed):
                pack=copy.deepcopy(self.pack)
                pack['pages'][2]['event'].update(changed)
                self.assertIn('non-submitting concept', ';'.join(quality.validate(pack)))

    def test_mock_requires_internal_approval_and_sourced_venue(self):
        for change in ('fiction_ledger','mock_brief_source','venue'):
            with self.subTest(change=change):
                pack=copy.deepcopy(self.pack); event=pack['pages'][2]['event']
                if change == 'venue':
                    event['facts']['venue']['status']='proposed'
                    expected='sourced venue'
                else:
                    event.pop(change); expected='approved brief source'
                self.assertIn(expected, ';'.join(quality.validate(pack)))

    def test_ordinary_concept_keeps_its_disclosure_requirement(self):
        event=self.pack['pages'][2]['event']
        event.pop('presentation'); event['calendar_enabled']=False
        self.assertIn('concept must disclose', ';'.join(quality.validate(self.pack)))

    def test_account_argument_needs_material_peer_rewrite(self):
        del self.pack['pages'][1]['account_argument']['peer_rewrite']
        self.assertIn('substitution', ';'.join(quality.validate(self.pack)))

    def test_publication_needs_own_receipt(self):
        self.pack['pages'][0]['release']['published'] = True
        self.assertIn('published lacks', ';'.join(quality.validate(self.pack)))

    def test_draft_url_not_presented_as_public(self):
        self.pack['pages'][0]['release']['public_url'] = 'https://example.com/proposed'
        self.assertIn('unpublished route', ';'.join(quality.validate(self.pack)))

    def test_guarded_patch_is_narrow_and_does_not_mutate(self):
        base = {'theme':{'height':40},'content':{'id':1}}
        desired = {'theme':{'height':48},'content':{'id':1}}
        self.assertEqual(quality.patch(base, copy.deepcopy(base), desired, ['/theme']), [{'op':'replace','path':'/theme/height','value':48}])
        self.assertEqual(base['theme']['height'],40)

    def test_patch_rejects_stale_current_state(self):
        with self.assertRaisesRegex(ValueError,'snapshot changed'):
            quality.patch({'theme':1},{'theme':2},{'theme':3},['/theme'])

    def test_patch_rejects_unrequested_action_change(self):
        with self.assertRaisesRegex(ValueError,'outside requested scope'):
            quality.patch({'action':1},{'action':1},{'action':2},['/theme'])

    def test_patch_pointer_escaping_and_array_replacement(self):
        self.assertEqual(quality.patch({'a/b':[1]}, {'a/b':[1]}, {'a/b':[2]}, ['/a~1b']), [{'op':'replace','path':'/a~1b','value':[2]}])
