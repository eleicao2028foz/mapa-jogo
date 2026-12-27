(function(){
const D = window.CIDADE;
const STATUS = s => { s=(s||'').toLowerCase(); if(s.startsWith('aprov')) return ['ok','Aprovado']; if(s.startsWith('parcial')) return ['parcial','Parcial / com ressalva']; if(s.startsWith('mantido')||s.startsWith('sem obj')) return ['parcial','Sem objeção explícita']; if(s.startsWith('pend')) return ['parcial','Pendente']; if(s.startsWith('prop')) return ['prop','Proposta']; if(s.startsWith('indef')) return ['def','Indefinido']; return ['def', s ? s.charAt(0).toUpperCase()+s.slice(1) : 'A definir']; };
const esc = s => String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const ext = (id, k, extra) => Object.assign({id, type:'fill-extrusion', source:'solids', filter:k, paint:{'fill-extrusion-color':['get','c'],'fill-extrusion-height':['get','t'],'fill-extrusion-base':['get','b'],'fill-extrusion-vertical-gradient':true}}, extra||{});
const K = v => ['==',['get','k'],v];
const style = {
  version: 8,   sources: { flats:{type:'geojson', data:D.flats}, solids:{type:'geojson', data:D.solids}, rotas:{type:'geojson', data:D.rotas || {type:'FeatureCollection', features:[]}} },
  light: {anchor:'map', position:[1.4, 200, 35], color:'#fff6e6', intensity:0.45},
  layers: [
    {id:'bg', type:'background', paint:{'background-color':'#3e86b6'}},
    {id:'mar', type:'fill', source:'flats', filter:K('mar'), paint:{'fill-color':'#3e86b6'}},
    {id:'raso', type:'fill', source:'flats', filter:K('raso'), paint:{'fill-color':'#7dbad6'}},
    {id:'espuma2', type:'fill', source:'flats', filter:K('espuma2'), paint:{'fill-color':'#9fd0e6','fill-opacity':0.7}},
    {id:'espuma', type:'fill', source:'flats', filter:K('espuma'), paint:{'fill-color':'#eef8fb','fill-opacity':0.85}},
    {id:'campo', type:'fill', source:'flats', filter:['in',['get','k'],['literal',['campo','grama']]], paint:{'fill-color':'#78a447'}},
    {id:'floresta-chao', type:'fill', source:'flats', filter:K('floresta-chao'), paint:{'fill-color':'#5b8a3c'}},
    {id:'areia', type:'fill', source:'flats', filter:K('areia'), paint:{'fill-color':'#e9d49c'}},
    {id:'lab-chao', type:'fill', source:'flats', filter:K('lab-chao'), paint:{'fill-color':'#d3c6a0'}},
    {id:'lote', type:'fill', source:'flats', filter:K('lote'), paint:{'fill-color':'#c7c3b8','fill-opacity':0.92}},
    {id:'lote-borda', type:'line', source:'flats', filter:K('lote'), paint:{'line-color':'#8d877a','line-width':1.5,'line-dasharray':[3,2]}},
    {id:'caminho', type:'fill', source:'flats', filter:['in',['get','k'],['literal',['caminho','trilha']]], paint:{'fill-color':['match',['get','k'],'trilha','#d9c69a','#e5d2a2']}},
    {id:'caminho-borda', type:'line', source:'flats', filter:K('caminho'), paint:{'line-color':'#c4ab78','line-width':1}},
    {id:'caminho-prop', type:'fill', source:'flats', filter:K('caminho_prop'), paint:{'fill-color':'#ead2a6'}},
    {id:'caminho-prop-borda', type:'line', source:'flats', filter:K('caminho_prop'), paint:{'line-color':'#c8662a','line-width':2.2,'line-dasharray':[3,2]}},
    {id:'patio', type:'fill', source:'flats', filter:K('patio'), paint:{'fill-color':'#ece2ca'}},
    {id:'margem_agua', type:'fill', source:'flats', filter:K('margem_agua'), paint:{'fill-color':'#cdbf8e'}},
    {id:'agua', type:'fill', source:'flats', filter:K('agua'), paint:{'fill-color':'#4f97c2'}},
    {id:'buraco', type:'fill', source:'flats', filter:K('buraco'), paint:{'fill-color':'#2a2622'}},
    {id:'zona-sup', type:'line', source:'flats', filter:K('zona-sup'), paint:{'line-color':['get','c'],'line-width':3,'line-dasharray':[2,1.5],'line-opacity':0.9}},
    ext('x-montanha', K('montanha')), ext('x-muros', K('muros')), ext('x-ponte', K('ponte')), ext('x-predios', K('predios')), ext('x-efeito', K('efeito'), {paint:{'fill-extrusion-opacity':0.78}}), ext('x-subsolo', K('subsolo')), ext('x-labirinto', K('labirinto')), ext('x-arvores', K('arvores')), ext('x-kerasi', K('kerasi')),
    // ---- subsolo (escondido até entrar) ----
    {id:'s-fantasma', type:'line', source:'flats', filter:['all',K('sub-fantasma'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'line-color':'#e9dfc8','line-opacity':0.35,'line-width':2,'line-dasharray':[2,2]}},
    {id:'s-ruas', type:'line', source:'flats', filter:['in',['get','k'],['literal',['caminho','caminho_prop']]], layout:{visibility:'none'}, paint:{'line-color':'#e9dfc8','line-opacity':0.16,'line-width':1}},
    {id:'s-piso', type:'fill', source:'flats', filter:['all',['in',['get','k'],['literal',['sub-piso','sub-piso2','sub-piso3']]],['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'fill-color':['match',['get','k'],'sub-piso2','#3f4a5c','sub-piso3','#2a2030','#8e8270']}},
    {id:'s-zona', type:'fill', source:'flats', filter:['all',K('sub-zona'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'fill-color':['get','c'],'fill-opacity':0.38}},
    {id:'s-zona-borda', type:'line', source:'flats', filter:['all',K('sub-zona'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'line-color':['get','c'],'line-width':2,'line-dasharray':[2,1.5]}},
    {id:'s-agua', type:'fill', source:'flats', filter:['all',K('sub-agua'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'fill-color':'#2f7fb0','fill-opacity':0.9}},
    {id:'s-poco', type:'fill', source:'flats', filter:['all',K('sub-poco'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'fill-color':'#14110f'}},
    ext('s-ext', ['all',['in',['get','k'],['literal',['sub-paredes','sub-escadas']]],['==',['get','a'],-1]], {layout:{visibility:'none'}}),
    {id:'rota-borda', type:'line', source:'rotas', layout:{'line-cap':'round','line-join':'round'}, paint:{'line-color':'#fffdf7','line-width':7,'line-opacity':0.85}},
    {id:'rota', type:'line', source:'rotas', layout:{'line-cap':'round','line-join':'round'}, paint:{'line-color':['match',['get','ramo'],'subida','#e0a020','descida','#8a4bd0','ferro','#c0392b','esconderijo','#2f8f6b','#1f6fb2'],'line-width':3.6,'line-dasharray':[2.2,1.4]}},
    {id:'s-liga', type:'line', source:'flats', filter:['all',K('liga-andares'),['==',['get','a'],-1]], layout:{visibility:'none'}, paint:{'line-color':['get','c'],'line-width':3.5,'line-dasharray':[2,1.2],'line-opacity':0.95}},
  ]
};
const SURF = style.layers.filter(l => !l.id.startsWith('s-') && l.id !== 'bg').map(l => l.id);
const SUBL = style.layers.filter(l => l.id.startsWith('s-')).map(l => l.id);
const SUBF = {'s-fantasma':'sub-fantasma','s-piso':null,'s-zona':'sub-zona','s-zona-borda':'sub-zona','s-agua':'sub-agua','s-poco':'sub-poco','s-ext':null};
const map = new maplibregl.Map({container:'map', style, center:D.center, zoom:15.75, pitch:56, bearing:-18, maxPitch:75, minZoom:12.0, maxZoom:20, maxBounds:D.bounds, attributionControl:false, antialias:true, canvasContextAttributes:{preserveDrawingBuffer:true}, preserveDrawingBuffer:true});
window._map = map;
const wide = () => window.innerWidth > 760;
function pad(){ map.setPadding({left: wide()?280:0, right: (!document.getElementById('side').hidden && wide())?400:0, top:0, bottom: wide()?130:100}); }
pad();
map.addControl(new maplibregl.NavigationControl({visualizePitch:true}), 'bottom-right');
map.addControl(new maplibregl.ScaleControl({unit:'metric'}), 'bottom-left');
let modo = 'sup', andar = -1;
function mk(el, ll, anchor){ return new maplibregl.Marker({element:el, anchor:anchor||'bottom'}).setLngLat(ll).addTo(map); }
map.on('load', () => {
  const img = new Image();
  img.onload = () => { map.addImage('grama', img); map.setPaintProperty('campo','fill-pattern','grama'); window._ready = true; };
  img.onerror = () => { window._ready = true; };
  img.src = D.grass;
  D.labels.forEach(l => { const el = document.createElement('div'); el.className = 'lbl ' + l.s; el.innerHTML = esc(l.t) + (l.sub ? '<small>'+esc(l.sub)+'</small>' : ''); el.onclick = e => { e.stopPropagation(); popup(l.p, l.ll); }; mk(el, l.ll); });
  D.npcs.forEach(n => { const el = document.createElement('div'); el.className = 'npc'; el.innerHTML = '<i></i>' + esc(n.t); el.onclick = e => { e.stopPropagation(); popup(n.p, n.ll); }; mk(el, n.ll, 'center'); });
  D.misMarks.forEach(m => { const el = document.createElement('div'); el.className = 'mis'; el.title = 'Missões aqui'; el.innerHTML = '!' + (m.n > 1 ? '<b>'+m.n+'</b>' : ''); el.onclick = e => { e.stopPropagation(); abrirCodex('missoes', m.alvo); }; mk(el, m.ll, 'center'); });
  D.subLabels.forEach(l => { const el = document.createElement('div'); el.className = 'slbl' + (l.p.startsWith('mon_') ? (l.a === -2 ? ' mon2' : ' mon') : ''); el.dataset.a = l.a; el.innerHTML = esc(l.t) + (l.andar ? '<em class="andarb">'+esc(l.andar)+'</em>' : '') + (l.sub ? '<small>'+esc(l.sub)+'</small>' : ''); el.onclick = e => { e.stopPropagation(); popup(l.p, l.ll); }; mk(el, l.ll, 'center'); });
  (D.trajeto || []).forEach(t => { const el = document.createElement('div'); el.className = 'passo ' + t.ramo; el.dataset.ramo = t.ramo; el.innerHTML = '<b>'+esc(t.n)+'</b><span>'+esc(t.t)+'<small>'+esc(t.andar)+'</small></span>'; el.onclick = e => { e.stopPropagation(); popup(t.p, t.ll); }; mk(el, t.ll, 'center'); });
  (D.passagens || []).forEach(t => { const el = document.createElement('div'); el.className = 'passagem'; el.dataset.vista = t.vista; el.innerHTML = esc(t.t); el.onclick = e => { e.stopPropagation(); popup(t.p, t.ll); }; mk(el, t.ll, 'top'); });
});
// ---------- popups ----------
let pop;
function htmlPlace(P){
  const [cls, txt] = STATUS(P.status);
  let h = '<div class="pp"><h3>'+esc(P.nome)+'</h3><span class="st '+cls+'">'+esc(txt)+'</span>';
  if (P.andar) h += '<div class="andarpp">Andar: <b>'+esc(P.andar)+'</b></div>';
  if (P.mapa) h += '<p class="mapa">'+esc(P.mapa)+'</p>';
  if (P.onde) h += '<p><span class="k">Onde fica</span><br>'+esc(P.onde)+'</p>';
  if (P.oque) h += '<p><span class="k">O que tem</span><br>'+esc(P.oque)+'</p>';
  if (P.missoes && P.missoes.length) h += '<p><span class="k">Missões</span></p><ul class="lst">'+P.missoes.map(m=>'<li>'+esc(m)+'</li>').join('')+'</ul>';
  if (P.loot && P.loot.length) h += '<p><span class="k">Loot</span></p><ul class="lst">'+P.loot.map(m=>'<li>'+esc(m)+'</li>').join('')+'</ul>';
  if (P.notas) h += '<p><span class="k">Notas</span><br>'+esc(P.notas)+'</p>';
  return h + '</div>';
}
function popup(key, lngLat, html){
  let P = D.places[key];
  if (key === 'arvore') P = {nome:'Árvore (cipreste, oliveira ou pinheiro)', status:'Proposta', oque:'Árvore decorativa. Na planilha está aprovado que as árvores ficam semitransparentes quando o personagem passa por baixo. As posições aqui são ilustrativas.'};
  if (!P && !html) return;
  if (pop) pop.remove();
  pop = new maplibregl.Popup({maxWidth:'380px', className:'pp-pop'}).setLngLat(lngLat).setHTML(html || htmlPlace(P)).addTo(map);
  requestAnimationFrame(() => {   // garante que o popup caiba na tela (acima da barra do Códex)
    const el = pop && pop.getElement(); if (!el) return;
    const r = el.getBoundingClientRect(), hud = document.getElementById('hud').getBoundingClientRect().top - 8;
    let dy = 0, dx = 0;
    if (r.bottom > hud) dy = r.bottom - hud; if (r.top - dy < 8) dy = r.top - 8;
    const sideR = document.getElementById('side').hidden ? innerWidth : document.getElementById('side').getBoundingClientRect().left - 8;
    if (r.right > sideR) dx = r.right - sideR; if (r.left - dx < 8) dx = r.left - 8;
    if (dx || dy) map.panBy([dx, dy], {duration: 300});
  });
}
window._popup = popup;
const CLICK_SUP = ['x-labirinto','lab-chao','x-predios','x-efeito','x-muros','x-montanha','x-subsolo','x-kerasi','x-arvores','buraco','agua','patio','caminho-prop','caminho','espuma','lote','areia','raso','mar','campo'];
const CLICK_SUB = ['s-ext','s-zona','s-poco','s-agua','s-piso'];
map.on('click', e => {
  const ls = (modo === 'sup' ? CLICK_SUP : CLICK_SUB).filter(l => map.getLayer(l));
  const f = map.queryRenderedFeatures(e.point, {layers: ls});
  if (f.length) popup(f[0].properties.p, e.lngLat);
});
map.on('mousemove', e => {
  const ls = modo === 'sup' ? ['x-labirinto','x-predios','x-efeito','x-muros','x-montanha','x-subsolo','x-kerasi','lote'] : ['s-zona','s-ext','s-poco'];
  map.getCanvas().style.cursor = map.queryRenderedFeatures(e.point, {layers: ls}).length ? 'pointer' : '';
});
// ---------- superfície × subsolo ----------
function setAndar(a){
  andar = a;
  SUBL.forEach(id => {
    const base = style.layers.find(l => l.id === id).filter;
    if (id === 's-ruas') return;
    const f = JSON.parse(JSON.stringify(base)); f[f.length-1] = ['==',['get','a'],a];
    map.setFilter(id, f);
  });
  document.body.classList.toggle('a1', a === -1); document.body.classList.toggle('a2', a === -2); document.body.classList.toggle('a3', a === -3); document.body.classList.toggle('a4', a === -4); document.body.classList.toggle('a5', a === -5); document.body.classList.toggle('a6', a === -6); document.body.classList.toggle('a7', a === -7); document.body.classList.toggle('a8', a === -8); document.body.classList.toggle('a9', a === -9); document.body.classList.toggle('a10', a === -10); document.body.classList.toggle('a11', a === -11); document.body.classList.toggle('a12', a === -12); document.body.classList.toggle('a13', a === -13); document.body.classList.toggle('a14', a === -14); document.body.classList.toggle('a15', a === -15); document.body.classList.toggle('a16', a === -16); document.body.classList.toggle('a17', a === -17); document.body.classList.toggle('a18', a === -18); document.body.classList.toggle('a19', a === -19); document.body.classList.toggle('a20', a === -20); document.body.classList.toggle('a21', a === -21); document.body.classList.toggle('a22', a === -22); document.body.classList.toggle('a23', a === -23); document.body.classList.toggle('a24', a === -24); document.body.classList.toggle('a25', a === -25); document.body.classList.toggle('a26', a === -26); document.body.classList.toggle('a27', a === -27); document.body.classList.toggle('a28', a === -28); document.body.classList.toggle('a29', a === -29); document.body.classList.toggle('a30', a === -30); document.body.classList.toggle('a31', a === -31); document.body.classList.toggle('a32', a === -32); document.body.classList.toggle('a33', a === -33); document.body.classList.toggle('a34', a === -34); document.body.classList.toggle('a35', a === -35); document.body.classList.toggle('a36', a === -36); document.body.classList.toggle('a37', a === -37); document.body.classList.toggle('a38', a === -38); document.body.classList.toggle('a39', a === -39); document.body.classList.toggle('a40', a === -40); document.body.classList.toggle('a41', a === -41); document.body.classList.toggle('a42', a === -42); document.body.classList.toggle('a43', a === -43); document.body.classList.toggle('a44', a === -44); document.body.classList.toggle('a45', a === -45); document.body.classList.toggle('a46', a === -46); document.body.classList.toggle('a47', a === -47); document.body.classList.toggle('a48', a === -48); document.body.classList.toggle('a49', a === -49); document.body.classList.toggle('a50', a === -50); document.body.classList.toggle('a51', a === -51); document.body.classList.toggle('a52', a === -52);
  document.querySelectorAll('#subbar [data-andar]').forEach(b => b.classList.toggle('on', +b.dataset.andar === a));
  const txt = (D.andaresVista || {})[String(a)] || '';
  const aa = document.getElementById('andarAtivo'); if (aa) aa.textContent = 'Andar em vista: ' + txt;
  const top = document.getElementById('andarAtual'); if (top) { top.innerHTML = 'Andar em vista: <b>'+esc(txt)+'</b>'; top.className = 'andar-sub'; }
  document.body.classList.toggle('vista-esc', a === -5);
}
function setModo(m, a){
  modo = m;
  const sub = m === 'sub';
  SURF.forEach(id => { const ck = layerCk[id]; map.setLayoutProperty(id, 'visibility', (!sub && (ck === undefined || ck)) ? 'visible' : 'none'); });
  SUBL.forEach(id => map.setLayoutProperty(id, 'visibility', sub ? 'visible' : 'none'));
  ['rota','rota-borda'].forEach(id => { if (map.getLayer(id)) map.setLayoutProperty(id, 'visibility', (!sub && !document.body.classList.contains('hide-traj')) ? 'visible' : 'none'); });
  map.setPaintProperty('bg', 'background-color', sub ? '#1f1b18' : '#3e86b6');
  map.setLight({anchor:'map', position:[1.4, 200, 35], color: sub ? '#ffe2b0' : '#fff6e6', intensity: sub ? 0.35 : 0.45});
  document.body.classList.toggle('sub', sub);
  document.getElementById('subbar').hidden = !sub;
  if (!sub) { const top = document.getElementById('andarAtual'); if (top) { top.innerHTML = 'Andar em vista: <b>Superfície (0)</b>'; top.className = 'andar-sup'; } document.body.classList.remove('vista-esc'); }
  document.querySelector('.hitem[data-c="subsolo"]')?.classList.toggle('on', sub);
  if (pop) pop.remove();
  if (sub) setAndar(a || andar);
}
window._setModo = setModo;
function verSubsolo(a){ setModo('sub', a || -1); map.flyTo({center: D.subCentro, zoom:16.35, pitch:48, bearing:-12, duration:1200}); }
window._verSubsolo = verSubsolo;

document.querySelectorAll('#torrebar [data-torre], #torrebar2 [data-torre], #torrebar3 [data-torre]').forEach(b => b.onclick = () => {
  const a = +b.dataset.torre;
  const centro = D[b.dataset.torreCentro] || D.torrePicoCentro;
  document.querySelectorAll('#torrebar [data-torre], #torrebar2 [data-torre], #torrebar3 [data-torre]').forEach(x => x.classList.toggle('on', x === b));
  if (!a) { setModo('sup'); if (centro) map.flyTo({center:centro, zoom:17.4, pitch:58, bearing:180, duration:1100}); return; }
  setModo('sub', a);
  if (centro) map.flyTo({center:centro, zoom:18.6, pitch:40, bearing:0, duration:1100});
});


document.querySelectorAll('#orcbar [data-orc]').forEach(b => b.onclick = () => {
  const andarOrc = +b.dataset.orc;
  const centro = D[b.dataset.orcCentro];
  document.querySelectorAll('#orcbar [data-orc]').forEach(x => x.classList.toggle('on', x === b));
  if (!andarOrc) { setModo('sup'); if (centro) map.flyTo({center:centro, zoom:16.8, pitch:58, bearing:180, duration:1100}); return; }
  setModo('sub', andarOrc);
  if (centro) map.flyTo({center:centro, zoom:18.6, pitch:40, bearing:0, duration:1100});
});

const TORRES_ANDARES = {
  pico1: {centro: 'torrePicoCentro', pisos: [0, -7, -8, -9, -10], keys: ['torre_pico_nevado', 'pico_nevado_montanha', 'torre_pico_terreo', 'torre_pico_andar1', 'torre_pico_andar2', 'torre_pico_andar3', 'quest_grimorium_flammels']},
  pico2: {centro: 'torrePico2Centro', pisos: [0, -11, -12, -13, -14], keys: ['torre_pico_nevado_2', 'torre2_terreo', 'torre2_andar1', 'torre2_andar2', 'torre2_andar3']},
  pico3: {centro: 'torrePico3Centro', pisos: [0, -15, -16, -17, -18], keys: ['torre_pico_nevado_3', 'torre3_terreo', 'torre3_andar1', 'torre3_andar2', 'torre3_andar3']},
  orc1: {centro: 'torreOrc1Centro', pisos: [0, -19, -20, -21, -22], keys: ['torre_orc_1', 'torre_orc_1_terreo', 'torre_orc_1_andar1', 'torre_orc_1_andar2', 'torre_orc_1_andar3']},
  orc2: {centro: 'torreOrc2Centro', pisos: [0, -23, -24, -25, -26], keys: ['torre_orc_2', 'torre_orc_2_terreo', 'torre_orc_2_andar1', 'torre_orc_2_andar2', 'torre_orc_2_andar3', 'caixa_quest_torre_orc_2']},
  orc3: {centro: 'torreOrc3Centro', pisos: [0, -27, -28, -29, -30], keys: ['torre_orc_3', 'torre_orc_3_terreo', 'torre_orc_3_andar1', 'torre_orc_3_andar2', 'torre_orc_3_andar3', 'caixa_quest_torre_orc_3']},
  orc4: {centro: 'torreOrc4Centro', pisos: [0, -31, -32, -33, -34], keys: ['torre_orc_4', 'torre_orc_4_terreo', 'torre_orc_4_andar1', 'torre_orc_4_andar2', 'torre_orc_4_andar3', 'caixa_quest_torre_orc_4']},
  orc5: {centro: 'torreOrc5Centro', pisos: [0, -35, -36, -37, -38], keys: ['torre_orc_5', 'torre_orc_5_terreo', 'torre_orc_5_andar1', 'torre_orc_5_andar2', 'torre_orc_5_andar3', 'caixa_quest_torre_orc_5']},
  orc6: {centro: 'torreOrc6Centro', pisos: [0, -39, -40, -41, -42], keys: ['torre_orc_6', 'torre_orc_6_terreo', 'torre_orc_6_andar1', 'torre_orc_6_andar2', 'torre_orc_6_andar3', 'caixa_quest_torre_orc_6']},
  orc7: {centro: 'torreOrc7Centro', pisos: [0, -43, -44, -45, -46], keys: ['torre_orc_7', 'torre_orc_7_terreo', 'torre_orc_7_andar1', 'torre_orc_7_andar2', 'torre_orc_7_andar3', 'caixa_quest_torre_orc_7']},
  castelo: {centro: 'castelinhoFortalezaCentro', pisos: [0, -47, -48, -49, -50, -51, -52], keys: ['fortaleza_principal_orc', 'castelinho_fortaleza_goblin', 'castelinho_fortaleza_goblin_terreo', 'castelinho_fortaleza_goblin_andar1', 'castelinho_fortaleza_goblin_andar2', 'castelinho_fortaleza_goblin_andar3', 'escada_subsolo_fortaleza_sudoeste', 'escada_subsolo_fortaleza_sudeste', 'escada_subsolo_fortaleza_noroeste', 'escada_subsolo_fortaleza_nordeste', 'escada_subsolo_fortaleza_centro', 'subsolo_fortaleza_goblin', 'subsolo2_fortaleza_goblin', 'escada_subsolo2_fortaleza']}
};
function torrePorLugar(key){
  if (!key) return null;
  for (const [id, info] of Object.entries(TORRES_ANDARES)) if (info.keys.includes(key)) return id;
  return null;
}
function selecionarTorre(id){
  const sel = document.getElementById('torreSel');
  if (sel && TORRES_ANDARES[id]) sel.value = id;
  atualizarBotaoSubsolo();
}
function atualizarBotaoSubsolo(){
  const b = document.getElementById('pisoSubsoloFort');
  const sel = document.getElementById('torreSel');
  if (b && sel) b.hidden = sel.value !== 'castelo';
  const b2 = document.getElementById('pisoSubsolo2Fort');
  if (b2 && sel) b2.hidden = sel.value !== 'castelo';
}
function irPisoTorre(piso){
  const sel = document.getElementById('torreSel');
  const info = TORRES_ANDARES[sel.value];
  if (!info) return;
  const a = info.pisos[piso];
  const centro = D[info.centro];
  document.querySelectorAll('#torresAndares [data-piso]').forEach(b => b.classList.toggle('on', +b.dataset.piso === piso));
  if (!a) { setModo('sup'); if (centro) map.flyTo({center: centro, zoom: 17.2, pitch: 58, bearing: 180, duration: 1100}); return; }
  setModo('sub', a);
  if (centro) map.flyTo({center: centro, zoom: 18.6, pitch: 40, bearing: 0, duration: 1100});
}
const torreSel = document.getElementById('torreSel');
if (torreSel) {
  torreSel.onchange = () => {
    atualizarBotaoSubsolo();
    document.querySelectorAll('#torresAndares [data-piso]').forEach(b => b.classList.remove('on'));
    const info = TORRES_ANDARES[torreSel.value];
    const centro = info && D[info.centro];
    if (centro) { if (modo !== 'sup') setModo('sup'); map.flyTo({center: centro, zoom: 16.8, pitch: 56, bearing: 180, duration: 900}); }
  };
}
document.querySelectorAll('#torresAndares [data-piso]').forEach(b => b.onclick = () => irPisoTorre(+b.dataset.piso));
atualizarBotaoSubsolo();
const _popupTorres = popup;
popup = function(key, lngLat, html){
  const id = torrePorLugar(key);
  if (id) selecionarTorre(id);
  return _popupTorres(key, lngLat, html);
};
window._popup = popup;

document.getElementById('bvoltar').onclick = () => { setModo('sup'); map.flyTo({center:D.center, zoom:15.75, pitch:56, bearing:-18, duration:1200}); };
const FOCO_ANDAR = {'-4': D.torreCentro, '-6': D.torreCentro, '-5': D.escCentro, '-7': D.torrePicoCentro, '-8': D.torrePicoCentro, '-9': D.torrePicoCentro, '-10': D.torrePicoCentro, '-11': D.torrePico2Centro, '-12': D.torrePico2Centro, '-13': D.torrePico2Centro, '-14': D.torrePico2Centro, '-15': D.torrePico3Centro, '-16': D.torrePico3Centro, '-17': D.torrePico3Centro, '-18': D.torrePico3Centro, '-19': D.torreOrc1Centro, '-20': D.torreOrc1Centro, '-21': D.torreOrc1Centro, '-22': D.torreOrc1Centro, '-23': D.torreOrc2Centro, '-24': D.torreOrc2Centro, '-25': D.torreOrc2Centro, '-26': D.torreOrc2Centro, '-27': D.torreOrc3Centro, '-28': D.torreOrc3Centro, '-29': D.torreOrc3Centro, '-30': D.torreOrc3Centro, '-31': D.torreOrc4Centro, '-32': D.torreOrc4Centro, '-33': D.torreOrc4Centro, '-34': D.torreOrc4Centro, '-35': D.torreOrc5Centro, '-36': D.torreOrc5Centro, '-37': D.torreOrc5Centro, '-38': D.torreOrc5Centro, '-39': D.torreOrc6Centro, '-40': D.torreOrc6Centro, '-41': D.torreOrc6Centro, '-42': D.torreOrc6Centro, '-43': D.torreOrc7Centro, '-44': D.torreOrc7Centro, '-45': D.torreOrc7Centro, '-46': D.torreOrc7Centro, '-47': D.castelinhoFortalezaCentro, '-48': D.castelinhoFortalezaCentro, '-49': D.castelinhoFortalezaCentro, '-50': D.castelinhoFortalezaCentro, '-51': D.castelinhoFortalezaCentro, '-52': D.castelinhoFortalezaCentro};
document.querySelectorAll('#subbar [data-andar]').forEach(b => b.onclick = () => { const a = +b.dataset.andar; setAndar(a); const c = FOCO_ANDAR[String(a)]; if (c) map.flyTo({center:c, zoom:(a === -5 ? 17.6 : 19.6), pitch:50, bearing:-10, duration:1100}); });
// ---------- ir até um alvo ----------
function irPara(key){
  const t = D.alvos[key]; if (!t) return;
  const a = t.a || 0;
  if (a && (modo !== 'sub' || andar !== a)) setModo('sub', a);
  if (!a && modo !== 'sup') setModo('sup');
  map.flyTo({center:t.ll, zoom:t.z, pitch:t.pitch, bearing:t.bearing, duration:1400, essential:true});
  map.once('moveend', () => { if (D.places[t.p]) popup(t.p, t.ll); });
}
window._irPara = irPara;
// ---------- botões de vista ----------
const b3=document.getElementById('b3d'), b2=document.getElementById('b2d');
function vista(m){
  if (modo !== 'sup') setModo('sup');
  b3.classList.toggle('on', m==='3d'); b2.classList.toggle('on', m==='2d');
  if (m==='2d') map.easeTo({pitch:0, bearing:0, zoom:15.4, center:D.center, duration:900});
  else map.easeTo({pitch:56, bearing:-18, zoom:15.75, center:D.center, duration:900});
}
window._modo = vista;
b3.onclick = () => vista('3d'); b2.onclick = () => vista('2d');
document.getElementById('btemplo').onclick = () => irPara('templo');
document.getElementById('blab').onclick = () => irPara('labirinto');
document.getElementById('bserra').onclick = () => { if (modo!=='sup') setModo('sup'); map.flyTo({center:D.serraCentro, zoom:15.5, pitch:62, bearing:30, duration:1400}); };
let gir = null;
document.getElementById('bgir').onclick = function(){
  if (gir) { cancelAnimationFrame(gir); gir = null; this.classList.remove('on'); return; }
  this.classList.add('on');
  const step = () => { map.setBearing(map.getBearing() + 0.15); gir = requestAnimationFrame(step); }; step();
};
document.getElementById('rosa').onclick = () => map.easeTo({bearing:0});
map.on('rotate', () => { document.querySelector('#rosa span').style.transform = 'rotate('+(-map.getBearing())+'deg)'; });
document.getElementById('bmin').onclick = () => document.getElementById('painel').classList.toggle('min');
const layerCk = {};
document.querySelectorAll('input[data-l]').forEach(ck => ck.addEventListener('change', () => {
  const l = ck.dataset.l, v = ck.checked;
  if (l === 'rotulos') return document.body.classList.toggle('hide-lbl', !v);
  if (l === 'trajeto') { document.body.classList.toggle('hide-traj', !v); ['rota','rota-borda'].forEach(id => { if (map.getLayer(id)) map.setLayoutProperty(id, 'visibility', (v && modo === 'sup') ? 'visible' : 'none'); }); return; }
  if (l === 'npcs') return document.body.classList.toggle('hide-npc', !v);
  const ids = l === 'lote' ? ['lote','lote-borda'] : l === 'predios' ? ['x-predios','x-efeito'] : ['x-'+l].concat(l === 'subsolo' ? ['buraco'] : []);
  ids.forEach(id => { layerCk[id] = v; if (modo === 'sup') map.setLayoutProperty(id, 'visibility', v ? 'visible' : 'none'); });
  if (l === 'subsolo') document.body.classList.toggle('hide-sub', !v);
}));
// ---------- Códex (barra inferior estilo Foz + painel lateral) ----------
const ICON = {
 missoes:'<path d="M14 8h18a4 4 0 0 1 4 4v24a4 4 0 0 1-4 4H16"/><path d="M14 8a4 4 0 0 0-4 4v4h8v-4a4 4 0 0 0-4-4z"/><path d="M18 18h12M18 24h12M18 30h8"/>',
 armas:'<path d="M34 8l6 0 0 6-18 18-6-6z"/><path d="M14 26l8 8M12 32l-4 4M10 28l10 10"/>',
 armaduras:'<path d="M16 8l8 4 8-4 8 6-4 8v16H12V22l-4-8z"/><path d="M24 12v26"/>',
 capacetes:'<path d="M10 30c0-10 6-18 14-18s14 8 14 18v6H28V26h-8v10H10z"/><path d="M24 12V6"/>',
 calcas:'<path d="M14 8h20l2 32h-8l-4-22-4 22h-8z"/><path d="M14 13h20"/>',
 botas:'<path d="M16 6h10v20l12 6v8H12V26z"/><path d="M12 34h26"/>',
 luvas:'<path d="M16 40V20l-4-6 4-2 4 6V8h4v10-12h4v12-10h4v14l4-4 3 3-7 9v10z"/>',
 escudos:'<path d="M24 6l14 5v10c0 9-6 15-14 20-8-5-14-11-14-20V11z"/><path d="M24 12v22M17 20h14"/>',
 sets:'<path d="M8 18l16-8 16 8-16 8z"/><path d="M8 26l16 8 16-8"/><path d="M8 34l16 8 16-8"/>',
 pocoes:'<path d="M20 6h8M21 6v10l-9 16a6 6 0 0 0 5 9h14a6 6 0 0 0 5-9l-9-16V6"/><path d="M15 30h18"/>',
 itens:'<path d="M10 18h28v20H10z"/><path d="M16 18v-6h16v6"/><path d="M10 26h28"/>',
 municoes:'<path d="M8 24h24"/><path d="M26 16l12 8-12 8"/><circle cx="12" cy="24" r="4"/>',
 utensilios:'<path d="M10 38 L22 18"/><path d="M18 14 l10-8 6 6-10 8z"/><path d="M28 8 l6 6"/>',
 talismas:'<path d="M24 6v8"/><circle cx="24" cy="8" r="2.2"/><path d="M18 16h12l-2 20h-8z"/><path d="M20 22h8"/>',
 magias:'<path d="M24 6l4 11 11 1-9 7 3 11-9-6-9 6 3-11-9-7 11-1z"/>',
 monstros:'<path d="M10 22c0-6 6-10 14-10s14 4 14 10-6 12-14 12-14-6-14-12z"/><path d="M14 14l-6-6M34 14l6-6M10 30l-4 6M38 30l4 6"/><circle cx="19" cy="21" r="1.5"/><circle cx="29" cy="21" r="1.5"/>',
 npcs:'<circle cx="24" cy="15" r="7"/><path d="M10 40c0-8 6-14 14-14s14 6 14 14"/>',
 subsolo:'<path d="M8 12h10v8h8v8h8v8h6"/><path d="M8 40h32"/>',
 grimorios:'<path d="M12 10h18a4 4 0 0 1 4 4v22H16a4 4 0 0 0-4 4V10z"/><path d="M16 36h18"/>',
 alquimia:'<path d="M18 8h12M20 8v8l-8 16a5 5 0 0 0 4 8h16a5 5 0 0 0 4-8l-8-16V8"/><path d="M16 30h16"/>',
 armadilhas:'<circle cx="24" cy="26" r="13"/><path d="M24 13v-5"/><path d="M14 16l-4-4M34 16l4-4"/><path d="M17 24c4 3 10 3 14 0M17 30c4-3 10-3 14 0"/>'
};
const RINGS = {missoes:'#e0b23c',armas:'#c8553a',armaduras:'#8a6f4e',capacetes:'#a8743a',calcas:'#7d8a4e',botas:'#6e5a3c',luvas:'#9a6a8a',escudos:'#4f8fd0',sets:'#b89ae0',pocoes:'#3fae8f',itens:'#b0874a',municoes:'#6a7b8a',utensilios:'#7a5a32',talismas:'#3d8b6e',magias:'#7a5ad0',monstros:'#c4472f',npcs:'#e59ac0',armadilhas:'#6b8e23',alquimia:'#6a4c93',grimorios:'#8a6236',subsolo:'#5d554b'};
const ORDEM = ['missoes','armas','armaduras','capacetes','calcas','botas','luvas','escudos','sets','pocoes','itens','municoes','utensilios','talismas','magias','monstros','npcs','armadilhas','alquimia','grimorios','subsolo'];
const hb = document.getElementById('hbtns');
ORDEM.forEach(c => {
  const b = document.createElement('button'); b.className = 'hitem'; b.dataset.c = c; b.type = 'button';
  const titulo = c === 'subsolo' ? 'Subsolo' : D.codex[c].titulo;
  b.innerHTML = '<div class="hring" style="--ring:'+RINGS[c]+'"><div class="hbtn"><svg viewBox="0 0 48 48">'+ICON[c]+'</svg></div></div><span class="hlabel">'+esc(titulo)+'</span>';
  b.onclick = () => { if (c === 'subsolo') { modo === 'sub' ? document.getElementById('bvoltar').click() : verSubsolo(-1); return; } abrirCodex(c); };
  hb.appendChild(b);
});
const side = document.getElementById('side'), sbody = document.getElementById('sbody');
document.getElementById('sclose').onclick = () => { side.hidden = true; document.querySelectorAll('.hitem').forEach(x => x.classList.toggle('on', x.dataset.c==='subsolo' && modo==='sub')); pad(); };
function tabelaRec(nome, rec){
  const L = ['20%','40%','60%','80%','100%'];
  let h = '<div class="rech">Receita: '+esc(nome)+'</div><table class="rec"><tr><th>Material</th><th>Peso</th>'+L.map(l=>'<th>'+l+'</th>').join('')+'<th>Mínimo</th></tr>';
  rec.forEach(r => { h += '<tr><td>'+esc(r.material)+'</td><td>'+esc(r.peso)+'</td>'+L.map(l=>'<td>'+esc(r.niveis[l]||'')+'</td>').join('')+'<td>'+esc(r.min)+'</td></tr>'; });
  h += '<tr><td colspan="2"><b>Armadura</b></td>'+L.map((l,i)=>'<td><b>'+(i+1)+'</b></td>').join('')+'<td></td></tr></table>';
  return h;
}
function card(it, i, cat, hl){
  const [cls, txt] = STATUS(it.status);
  let h = '<div class="card'+(hl?' hl open':'')+'" data-i="'+i+'"><div class="ch"><b>'+esc(it.nome)+'</b><span class="st '+cls+'">'+esc(txt)+'</span></div><div class="cb"><dl>';
  (it.campos||[]).forEach(([k,v]) => { h += '<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>'; });
  h += '</dl>';
  if (it.receita) h += tabelaRec(it.nome, it.receita) + '<p class="sub">'+esc(it.receitaNota||'')+'</p>';
  if (it.receitas) { Object.keys(it.receitas).forEach(k => h += tabelaRec(k, it.receitas[k])); h += '<p class="sub">'+esc(it.receitaNota||'')+'</p>'; }
  if (it.lista) h += '<div class="rech">'+esc(it.lista[0])+'</div><ul class="lst">'+it.lista.slice(1).map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>';
  if (it.alvo && D.alvos[it.alvo]) h += '<button class="ver" data-alvo="'+esc(it.alvo)+'">Ver no mapa</button>';
  return h + '</div></div>';
}
function abrirCodex(cat, alvoHL){
  const C = D.codex[cat];
  document.getElementById('stit').textContent = C.titulo + ' (' + C.itens.length + ')';
  const filtro = document.getElementById('sfiltro');
  if (cat === 'alquimia') {
    filtro.innerHTML = '<input id="buscaAlq" type="search" placeholder="Buscar receita, nível, vocação ou material" aria-label="Buscar na Alquimia" style="width:100%;box-sizing:border-box;border:1px solid #b7aa90;border-radius:8px;padding:5px 8px;font-size:12px">';
  } else {
    filtro.textContent = cat === 'missoes' ? 'Clique numa missão para voar até o local e ver todos os detalhes.' : 'Dados da planilha design_jogo.xlsx. Clique num item para abrir; "Ver no mapa" leva ao local.';
  }
  let gAnt = null;
  sbody.innerHTML = C.itens.map((it, i) => { let h = ''; if (it.grupo && it.grupo !== gAnt) { gAnt = it.grupo; h = '<div class="grp">'+esc(it.grupo)+'</div>'; } return h + card(it, i, cat, alvoHL && it.alvo === alvoHL); }).join('');
  sbody.scrollTop = 0;
  sbody.querySelectorAll('.card').forEach(el => {
    const it = C.itens[+el.dataset.i];
    el.querySelector('.ch').onclick = () => {
      el.classList.toggle('open');
      if (cat === 'missoes' && el.classList.contains('open') && it.alvo) { sbody.querySelectorAll('.card.hl').forEach(x=>x.classList.remove('hl')); el.classList.add('hl'); voarMissao(it); }
    };
  });
  sbody.querySelectorAll('.ver').forEach(b => b.onclick = e => { e.stopPropagation(); const it = C.itens[+b.closest('.card').dataset.i]; cat === 'missoes' ? voarMissao(it) : irPara(b.dataset.alvo); });
  const busca = document.getElementById('buscaAlq');
  if (busca) busca.oninput = () => {
    const q = busca.value.trim().toLowerCase();
    sbody.querySelectorAll('.card').forEach(el => {
      el.style.display = !q || el.textContent.toLowerCase().includes(q) ? '' : 'none';
    });
    sbody.querySelectorAll('.grp').forEach(g => {
      let n = g.nextElementSibling, vis = false;
      while (n && !n.classList.contains('grp')) { if (n.classList.contains('card') && n.style.display !== 'none') vis = true; n = n.nextElementSibling; }
      g.style.display = vis ? '' : 'none';
    });
  };
  side.hidden = false; pad();
  document.querySelectorAll('.hitem').forEach(x => x.classList.toggle('on', x.dataset.c === cat || (x.dataset.c==='subsolo' && modo==='sub')));
  const first = sbody.querySelector('.card.hl'); if (first) first.scrollIntoView({block:'nearest'});
}
window._abrirCodex = abrirCodex;
function voarMissao(it){
  const t = D.alvos[it.alvo]; if (!t) return;
  if (modo !== 'sup' && !t.a) setModo('sup');
  map.flyTo({center:t.ll, zoom:t.z, pitch:t.pitch, bearing:t.bearing, duration:1400, essential:true});
  const [cls, txt] = STATUS(it.status);
  let h = '<div class="pp"><h3>'+esc(it.nome)+'</h3><span class="st '+cls+'">'+esc(txt)+'</span>';
  it.campos.forEach(([k,v]) => h += '<p><span class="k">'+esc(k)+'</span><br>'+esc(v)+'</p>');
  h += '</div>';
  map.once('moveend', () => popup(null, t.ll, h));
}
window._voarMissao = i => voarMissao(D.codex.missoes.itens[i]);
window.addEventListener('resize', pad);
})();
