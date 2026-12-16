import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const source = fs.readFileSync(new URL('../Skills/folloze-native-content-lightbox/assets/item.fragment.html', import.meta.url),'utf8').split('<script>')[1].split('</script>')[0];
const board = 'https://boards.example.net/pursuit';
function mount({address=board,item=board+'/items/finance',storage=new Map()}={}) {
  const reports=[], events={};
  const button={dataset:{fzItem:item},disabled:true,focus(){reports.push('focus')},addEventListener(k,fn){events[k]=fn}};
  const root={dataset:{fzReader:board},isConnected:true,querySelectorAll(){return [button]}};
  const location=new URL(address);
  location.assign=url=>{location.href=url;reports.push('visit')};
  const ctx={URL,location,requestAnimationFrame:f=>f(),setInterval(f){events.watch=f},clearInterval(){},
    document:{querySelector(){return root},readyState:'complete'},
    sessionStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)},
    window:{scrollY:630,scrollTo({top}){reports.push(top)},flzAnalytic(n,p){reports.push([n,p])},addEventListener(k,fn){events[k]=fn}}};
  vm.runInNewContext(source,ctx);
  return {location,button,events,storage,reports};
}
test('same board returns once with the resource focused and no sensitive analytics',()=>{
  const c=mount();
  assert.equal(c.button.disabled,false);
  c.events.click();
  assert.equal(c.location.href,board+'/items/finance');
  assert.equal(JSON.stringify(c.reports[0]),'["content_open",{"text":"Open item","area":"Resources"}]');
  c.events.watch();c.location.href=board+'/';c.events.watch();c.events.watch();
  assert.deepEqual(c.reports.slice(1),['visit','focus',630]);assert.equal(c.storage.size,0);
});
test('reload and browser back restore the card',()=>{
  const a=mount();a.events.click();
  const b=mount({storage:a.storage});
  assert.deepEqual(b.reports,['focus',630]);assert.equal(b.storage.size,0);
  const c=mount();c.events.click();c.location.href=board;c.events.pageshow();
  assert.deepEqual(c.reports.slice(-2),['focus',630]);
});
test('different origins, other boards, private links and invalid item paths stay disabled',()=>{
  for (const item of ['http://boards.example.net/pursuit/items/x',board+'/items/',board+'/items/x?a=1',board+'/items/x#part',board+'/items/x/y',board+'/items/%2e%2e',board+'-two/items/x','https://elsewhere.example.net/pursuit/items/x','invalid']){
    const result=mount({item});assert.equal(result.button.disabled,true,item);assert.equal(result.events.click,undefined);
  }
  assert.equal(mount({address:board+'-other'}).button.disabled,true);
});
