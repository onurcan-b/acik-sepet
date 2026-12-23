"use strict";
const $ = id => document.getElementById(id);
const fmt = (n, digits = 2) => Number.isFinite(n)
  ? new Intl.NumberFormat("tr-TR", {minimumFractionDigits: digits, maximumFractionDigits: digits}).format(n) : "—";
const pct = n => Number.isFinite(n) ? (n > 0 ? "+" : n < 0 ? "−" : "") + "%" + fmt(Math.abs(n)) : "—";
const share = n => Number.isFinite(n) ? "%" + fmt(n * 100, 1) : "—";
const dateText = value => {
  const d = new Date(value + "T00:00:00Z");
  return Number.isNaN(d.valueOf()) ? "—" : d.toLocaleDateString("tr-TR", {timeZone:"UTC", day:"numeric", month:"long", year:"numeric"});
};
const trend = n => Number.isFinite(n) ? n > 0.005 ? "up" : n < -0.005 ? "down" : "" : "";
function set(id, value, style = "") {
  const el = $(id);
  el.textContent = value;
  el.classList.remove("up", "down");
  if (style) el.classList.add(style);
}
function cell(row, value, cls) {
  const td = document.createElement("td");
  td.textContent = value;
  if (cls) td.classList.add(cls);
  row.appendChild(td);
}
function changeCell(row, value, quality) {
  const td = document.createElement("td");
  td.textContent = pct(value);
  const cls=trend(value); if(cls)td.classList.add(cls);
  if(Number.isFinite(value)&&quality!=="recent"){
    const badge=document.createElement("small"); badge.textContent=quality==="limited"?" · sınırlı":" · bilinmiyor";
    badge.className="comparison-badge";badge.title="İki tarihteki kaynak güncelliği";td.append(badge);
  }
  row.append(td);
}
function svgTag(tag, attrs, value) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k,v] of Object.entries(attrs)) node.setAttribute(k, v);
  if (value !== undefined) node.textContent = value;
  return node;
}
let data, days = [], range = "all", selected = 0, svg, cursor, chosenPoint, plot;
function valid(row) { return Number.isFinite(row.index) && row.unavailable !== true; }
function updateDetail() {
  const row = days[selected];
  if (!row) return;
  set("point-detail", dateText(row.date) + " · Endeks " + (valid(row) ? fmt(row.index,4) : "—")
    + " · Kapsam " + share(row.coverage) + " · Güncellik " + share(row.fresh));
  const x = plot.x(selected);
  cursor.setAttribute("x1", x);
  cursor.setAttribute("x2", x);
  chosenPoint.setAttribute("visibility", valid(row) ? "visible" : "hidden");
  if (valid(row)) {
    chosenPoint.setAttribute("cx", x);
    chosenPoint.setAttribute("cy", plot.y(row.index));
  }
}
function selectDay(index) {
  selected = Math.min(days.length - 1, Math.max(0, index));
  $("date-slider").value = selected;
  updateDetail();
}
function renderChart(reset = true) {
  const chart = $("chart");
  days = range === "all" ? data.series : data.series.slice(-Number(range));
  if (!days.length) { chart.textContent = "Karşılaştırılabilir gözlem yok."; return; }
  const w = Math.max(270, Math.floor(chart.clientWidth));
  const h = w < 500 ? 215 : 320, m = {left:52,right:14,top:15,bottom:29};
  const width = w-m.left-m.right, height = h-m.top-m.bottom;
  const values = days.filter(valid).map(r=>r.index);
  let min = values.length ? Math.min(...values) : 99, max = values.length ? Math.max(...values) : 101;
  const padding = Math.max((max-min)*.09,.12);
  min -= padding; max += padding;
  const x = i => m.left + i*width/Math.max(days.length-1, 1);
  const y = value => m.top + (max-value)*height/(max-min);
  plot = {x,y};
  svg = svgTag("svg",{viewBox:"0 0 "+w+" "+h,role:"img","aria-label":"Market endeksi tarih grafiği"});
  for(let i=0;i<5;i++){
    const v=min+(max-min)*i/4, dy=y(v);
    svg.append(svgTag("line",{x1:m.left,x2:w-m.right,y1:dy,y2:dy,class:"axis"}));
    svg.append(svgTag("text",{x:m.left-8,y:dy+4,"text-anchor":"end"},fmt(v,1)));
  }
  const tickCount = w<500?3:5;
  const ticks = new Set(Array.from({length:tickCount},(_,i)=>Math.round(i*(days.length-1)/(tickCount-1))));
  for(const i of ticks){
    const row=days[i], label=row.date.slice(8,10)+"."+row.date.slice(5,7);
    svg.append(svgTag("text",{x:x(i),y:h-7,"text-anchor":i===0?"start":i===days.length-1?"end":"middle"},label));
  }
  const events = data.events.filter(e=>days.some(r=>r.date===e.date));
  for (const event of events) {
    const i=days.findIndex(r=>r.date===event.date), dx=x(i);
    const line=svgTag("line",{x1:dx,x2:dx,y1:m.top,y2:h-m.bottom,class:"event"});
    line.append(svgTag("title",{},dateText(event.date)+": "+event.label)); svg.append(line);
  }
  let path="", inRun=false;
  for(let i=0;i<days.length;i++){
    const row=days[i];
    if(!valid(row)){inRun=false;continue;}
    path+=(inRun?"L":"M")+x(i).toFixed(2)+","+y(row.index).toFixed(2)+" ";
    inRun=true;
  }
  svg.append(svgTag("path",{d:path,class:"series"}));
  days.forEach((row,i)=>{
    if(!valid(row))return;
    if(Number.isFinite(row.coverage)&&row.coverage<0.99999){
      svg.append(svgTag("circle",{cx:x(i),cy:y(row.index),r:2.1,class:"partial"}));
    }else if(!valid(days[i-1]??{})&&!valid(days[i+1]??{})){
      svg.append(svgTag("circle",{cx:x(i),cy:y(row.index),r:2,fill:"#006a55"}));
    }
  });
  cursor=svgTag("line",{y1:m.top,y2:h-m.bottom,class:"cursor"});
  chosenPoint=svgTag("circle",{r:4.5,class:"selected"});
  svg.append(cursor,chosenPoint);
  svg.addEventListener("pointermove",e=>{
    if(e.pointerType==="touch")return;
    const rect=svg.getBoundingClientRect();
    selectDay(Math.round(((e.clientX-rect.left)*w/rect.width-m.left)/width*(days.length-1)));
  });
  svg.addEventListener("click",e=>{
    const rect=svg.getBoundingClientRect();
    selectDay(Math.round(((e.clientX-rect.left)*w/rect.width-m.left)/width*(days.length-1)));
  });
  chart.replaceChildren(svg);
  $("date-slider").max = days.length-1;
  selectDay(reset?days.length-1:selected);
  const list=$("events");
  list.replaceChildren();
  for(const e of events){
    const li=document.createElement("li"), a=document.createElement("a");
    a.href=e.source;a.textContent=dateText(e.date)+" · "+e.label;li.append(a);list.append(li);
  }
}
function renderCategories(){
  const target=$("category-table"),p=$("category-period").value;
  target.replaceChildren();
  for(const item of data.categories){
    const row=document.createElement("tr"), change=item.changes[p];
    cell(row,item.label);cell(row,fmt(item.index));changeCell(row,change,item.comparison_quality[p]);cell(row,share(item.coverage));target.append(row);
  }
}
function renderProducts(){
  const p=$("product-period").value, cat=$("product-category").value,
    query=$("product-search").value.trim().toLocaleLowerCase("tr-TR"),sort=$("product-sort").value;
  const rows=data.products.filter(item=>(!cat||item.group===cat)&&item.label.toLocaleLowerCase("tr-TR").includes(query));
  rows.sort((a,b)=>{
    if(sort==="name")return a.label.localeCompare(b.label,"tr");
    const x=a.changes[p],y=b.changes[p];
    if(!Number.isFinite(x))return Number.isFinite(y)?1:a.label.localeCompare(b.label,"tr");
    if(!Number.isFinite(y))return -1;
    return sort==="up"?y-x:sort==="down"?x-y:Math.abs(y)-Math.abs(x);
  });
  set("product-count",rows.length+" ürün tipi · "+rows.filter(r=>Number.isFinite(r.changes[p])).length+" karşılaştırılabilir");
  const target=$("product-table");target.replaceChildren();
  for(const item of rows){
    const row=document.createElement("tr"), change=item.changes[p];
    cell(row,item.label);cell(row,fmt(item.index));changeCell(row,change,item.comparison_quality[p]);cell(row,fmt(item.skus,0));target.append(row);
  }
  if(!rows.length){const row=document.createElement("tr");const td=document.createElement("td");td.colSpan=4;td.textContent="Aramaya uygun ürün yok.";row.append(td);target.append(row);}
}
function init(value){
  data=value;
  const q=data.quality, attempt=data.attempt, warnings=[];
  const unavailable=q.unavailable===true||!Number.isFinite(data.index);
  const missing=data.categories.filter(c=>c.index===null).map(c=>c.label);
  if(attempt.status==="rejected"||attempt.status==="failed")warnings.push("Son tarama başarısız; önceki yayın korunuyor.");
  if(attempt.retained_count)warnings.push(attempt.retained_count+" ürün tipinde önceki aynı gün ölçümü kullanıldı.");
  if(unavailable)warnings.push("Son günün endeksi yayımlanamadı.");
  if(missing.length)warnings.push("Yayımlanamayan kategoriler: "+missing.join(", ")+".");
  if(q.coverage_alert||data.coverage<.9)warnings.push("Kapsama uyarısı.");
  if(q.freshness_alert)warnings.push("Kaynak güncelliği sınırlı.");
  if(!Number.isFinite(q.fresh_within_1_day_share))warnings.push("Kaynak güncelliği bilinmiyor.");
  const status=$("status");
  status.textContent=warnings.length?warnings.join(" "):"Son veri yayımlandı. Kapsam ve güncellik için kalite bölümüne bakın.";
  status.classList.toggle("warning",warnings.length>0);
  $("timestamp").textContent="Son seri noktası: "+dateText(data.date)+(attempt.checked_at?" · Son tarama: "+new Date(attempt.checked_at).toLocaleString("tr-TR",{timeZone:"Europe/Istanbul"})+" TSİ":"");
  set("index",unavailable?"—":fmt(data.index));
  $("baseline").textContent="Baz: "+dateText(data.baseline)+" = 100"+(Number.isFinite(data.since)&&!unavailable?" · "+pct(data.since):"");
  for(const [id,p] of [["daily","1"],["weekly","7"],["monthly","30"]]){const n=unavailable?null:data.changes[p];set(id,pct(n),trend(n));}
  set("coverage",share(data.coverage));set("fresh",share(q.fresh_within_1_day_share));
  set("contributors",fmt(q.headline_types,0)+" / "+fmt(q.headline_skus,0));set("collected",fmt(q.collected_skus,0));
  for(const item of data.categories){const o=document.createElement("option");o.value=item.id;o.textContent=item.label;$("product-category").append(o);}
  for(const b of document.querySelectorAll("[data-range]")){
    b.setAttribute("aria-pressed",String(b.dataset.range===range));
    b.addEventListener("click",()=>{range=b.dataset.range;for(const c of document.querySelectorAll("[data-range]"))c.setAttribute("aria-pressed",String(c===b));renderChart();});
  }
  $("date-slider").addEventListener("input",e=>selectDay(Number(e.target.value)));
  $("category-period").addEventListener("change",renderCategories);
  for(const id of ["product-category","product-period","product-sort"])$(id).addEventListener("change",renderProducts);
  $("product-search").addEventListener("input",renderProducts);
  renderChart();renderCategories();renderProducts();
  let width=$("chart").clientWidth;
  new ResizeObserver(()=>{const next=$("chart").clientWidth;if(next!==width){width=next;renderChart(false);}}).observe($("chart"));
}
fetch("./data.json").then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}).then(init).catch(e=>{
  $("status").textContent="Veri yüklenemedi. Daha sonra tekrar deneyin veya GitHub deposuna bakın.";
  $("status").classList.add("warning");console.error(e);
});
