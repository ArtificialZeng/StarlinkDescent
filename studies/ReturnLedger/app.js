const $=id=>document.getElementById(id),num=n=>Number(n).toLocaleString('en-US'),pct=n=>Number(n).toFixed(1)+'%';
let cn=location.hash==='#zh',mode=0,year=2025,rolling=0;
const tr=(a,b)=>cn?b:a,txt=(k,a,b)=>$(k).textContent=tr(a,b),sign=x=>x>0?'+'+num(x):num(x);
function group(id,opts,active,run){
 const h=$(id);h.replaceChildren();
 opts.forEach((label,i)=>{const b=document.createElement('button');b.textContent=label;b.setAttribute('aria-pressed',i===active);
 b.onclick=()=>{run(i);[...h.children].forEach((x,j)=>x.setAttribute('aria-pressed',i===j))};h.appendChild(b)})
}
function table(id,header,rows,marked){
 const row=(s,i,h)=>'<tr class="'+(marked.includes(i)?'emph':'')+'">'+s.map(v=>'<'+h+'>'+v+'</'+h+'>').join('')+'</tr>';
 $(id).innerHTML='<table><thead>'+row(header,-1,'th')+'</thead><tbody>'+rows.map((r,i)=>row(r,i,'td')).join('')+'</tbody></table>'
}
function byYear(r){return [r.impact,r.gc_count,r.gc_dry_g/1e6][mode]}
function pick(r){
 year=r.year;for(let el of $('bars').children)el.classList.toggle('active',+el.dataset.year===year);
 const value=mode===2?byYear(r).toFixed(2)+' t':num(byYear(r))+tr(' records',' 条记录');
 const share=mode===2?(r.gc_star_g/1e6).toFixed(2)+' t':num(mode===0?r.impact_star:r.gc_star);
 $('annualRead').innerHTML='<b>'+year+'　'+value+'</b><span>'+tr('Starlink names','星链名称匹配')+'　'+share+'</span>'
}
function annual(){
 const source=mode===0?'CelesTrak':'GCAT';
 $('annual').textContent=source+tr(' · ',' · ')+(mode===2?tr('Dry mass by year, tonnes','各年干质量，吨'):tr('Records per year','各年记录数'));
 const max=Math.max(...data.annual.map(byYear));$('bars').replaceChildren();
 for(const r of data.annual){
  const b=document.createElement('button'),h=90*byYear(r)/max;b.dataset.year=r.year;if(r.year>=2023)b.classList.add('recent');
  b.setAttribute('aria-label',r.year+' '+(mode===2?byYear(r).toFixed(2)+' t':byYear(r)));
  b.innerHTML='<i style="height:'+h+'%"></i>'+([1957,1970,1980,1990,2000,2010,2026].includes(r.year)?'<span>'+r.year+'</span>':'');
  if(byYear(r)===max&&!$('bars').querySelector('b'))b.innerHTML+='<b style="bottom:92%">'+num(Math.round(max))+'</b>';
  b.onpointerenter=b.onfocus=b.onclick=()=>pick(r);$('bars').appendChild(b)
 }
 pick(data.annual.find(r=>r.year===year));
 txt('scope','Choose a bar for its year. Orange marks 2023 onward. The dark bar is selected. The final year is incomplete. A name match includes only records with a Starlink prefix.','选择柱形查看各年数值。橙色代表 2023 年以来，深色为当前年份。2026 年只有部分数据。星链按名称前缀识别。')
}
function move(){
 let r=data.dates[+$('end').value];let a=rolling?r.rolling_prior:r.prior,b=rolling?r.rolling_recent:r.recent;
 $('sliderTitle').textContent=r.date;
 $('sliderData').textContent=num(b)+'  /  '+num(a)+'　(' +sign(b-a)+')';
 txt('sliderInfo',(rolling?'Trailing four years':'Since 1 January 2023')+' / all earlier records. Difference in parentheses.',(rolling?'往前四年':'2023 年元旦起')+'的累计数 / 此前总数，括号内为相差条数。')
}
function init(){
 document.documentElement.lang=cn?'zh-CN':'en';
 $('lang').textContent=tr('简体中文','English');
 txt('tag','Spaceflight  /  1957 – 20 December 2026','航天档案　/　1957 年至 2026 年 12 月 20 日');
 txt('title','Four years of payload reentry records surpass the previous 65','四年内的载荷再入记录超过此前 65 年总和');
 document.title=$('title').textContent;
 if(cn)$('title').innerHTML='<span>四年内的</span><span>载荷再入记录</span><span>超过此前 65 年总和</span>';
 $('lead').innerHTML=tr('Since January 2023, <b>3,728</b> Earth payload records in CelesTrak carry an impact code and a decay date. The entire earlier record contains <b>3,669</b>. Include landings and the result reverses.','在 CelesTrak 地球载荷目录里，带有 IMP 标记和衰减日期的记录，2023 年元旦以来有 <b>3,728</b> 条，此前共有 <b>3,669</b> 条。把标为着陆的记录也算进来，结果会反转。');
 $('split').innerHTML='<div><small>1957 – 2022</small><b>3,669</b></div><div><small>2023 – '+tr('20 Dec 2026','2026 年 12 月 20 日')+'</small><b>3,728</b></div>';
 txt('measure','50.4% of 7,397 records fall in the later period. The line marks half. An IMP code does not mean debris reached the ground.','近期占 7,397 条记录的 50.4%。竖线标出一半。IMP 标记不能证明残骸抵达地面。');
 group('view',['SATCAT','GCAT',tr('Dry mass','干质量')],mode,i=>{mode=i;annual()});annual();
 txt('num1','01　/　When the count changed','01　/　交叉点');
 txt('timeH','The December file was ahead by one','12 月 2 日的档案只多了一条');
 txt('timeP','Using the latest file and sorting by decay date, the recent count tied the earlier one on 1 December and passed it on 2 December. Change the comparison to a rolling four-year window and it passed the older count on 3 July.','按最新文件中的衰减日期排序，近期记录在 12 月 1 日追平、12 月 2 日超过此前总数。改用滚动四年窗口，近期记录在 7 月 3 日已超过更早的记录。');
 group('period',[tr('Since 2023','从 2023 年起'),tr('Last four years','滚动四年')],rolling,i=>{rolling=i;move()});move();
 txt('archive','We checked 75 archived SATCAT files from 6 October to 20 December 2026. The earlier count stayed at 3,669. The 2 December file is the first in this series to show more recent records. Five releases are shown below. Select a date to inspect its source.','核对 DODGE 在 2026 年 10 月 6 日至 12 月 20 日的 75 个历史版本，早期总数始终为 3,669 条。12 月 2 日版是这组档案中首个显示近期记录更多的版本。下表列出五版，点击日期可打开存档页。');
 table('release',cn?['档案日期','此前','2023 年起','相差']:['Archive date','Earlier','Since 2023','Difference'],data.snapshots.map(r=>['<a href="https://github.com/GautamTalksDev/dodge/releases/tag/day-'+r.snapshot+'">'+r.snapshot+'</a>',num(r.earlier),num(r.recent),sign(+r.delta)]),[2]);
 txt('lag','The 2 December file added six qualifying records relative to 1 December. Five carried earlier dates. That is why a catalog update cannot be read as six returns that day.','12 月 2 日版比前一版新增 6 条符合条件的记录，其中 5 条标注的日期更早。由此不能推断当天发生了六次再入。');
 txt('rollnote','The slider reconstructs counts from the 21 December UTC download. The table uses archived releases. The two histories can differ. The rolling comparison had last been above half in December 1970.','滑块按 12 月 21 日 UTC 下载的目录回算，表格采用当时发行的历史文件。两者的数字会有差别。滚动四年占比上一次高于一半是在 1970 年 12 月。');
 txt('num2','02　/　Object count and mass','02　/　数量与质量');
 txt('massH','More objects, less than a quarter of the mass','数量超过一半，干质量不到四分之一');
 txt('massP','Jonathan McDowell’s GCAT distinguishes natural decay and active deorbit from landings. For Earth payloads with S identifiers in the first two categories, the period since January 2023 accounts for 3,765 of 6,803 objects but only about 846 of 3,878 tonnes of listed dry mass.','乔纳森·麦克道尔的 GCAT 目录把自然衰减和主动离轨与着陆分开记录。在前两类 S 编号地球载荷中，2023 年以来有 3,765 个，占 6,803 个的一半以上。它们的目录干质量合计约 846 吨，全期约 3,878 吨。');
 $('shares').innerHTML='<div><b>55.3%</b><small>'+tr('Recent share of GCAT objects','近期对象数量占比')+'</small></div><div><b>21.8%</b><small>'+tr('Recent share of GCAT dry mass','近期干质量占比')+'</small></div>';
 txt('uncertain','GCAT flags 3,423 dry masses as estimates. Raising all recent estimates by 20% and lowering the earlier ones by 20% gives a recent share of 26.4%. Reversing those changes gives 17.7%. These are stress tests.','GCAT 将 3,423 条干质量标为估算。若近期估算值全部调高 20%、早期全部调低 20%，近期占比为 26.4%。反向调整为 17.7%。这只是两种敏感性情景。');
 txt('massLimit','Five earlier records list zero dry mass. Attached objects are excluded from each dry mass. The totals cannot tell us how much material burned up, reached the surface or entered the atmosphere as pollutants.','早期有五条干质量为零。各对象干质量不含附着物。从合计值无法得知烧蚀量、到达地表的质量或大气污染物的排放量。');
 txt('num3','03　/　Definitions and limits','03　/　统计范围');
 txt('otherH','Which records count?','把哪些记录算进来？');
 txt('otherP','The historical totals change with the definition. Of 3,728 recent CelesTrak records, 1,653 carry a Starlink name. Without those names in either period, the recent share falls to 37.8%. A shorter comparison shows growth outside that group too. Over equal 1,450-day periods starting in January 2019 and January 2023, other names rose from 426 to 2,075 records.','历史总量取决于统计范围。CelesTrak 近期的 3,728 条记录中有 1,653 条使用星链名称。两段都剔除星链名称后，近期占比降至 37.8%。另取 2019 年和 2023 年元旦起各 1,450 天，其他名称的记录也从 426 条升到 2,075 条。');
 let keys=[0,1,2,3,4,7,13,14,15],labels=cn?['SATCAT 载荷 IMP','另计载荷着陆','另计火箭体 IMP','所有类型 IMP','载荷 IMP 去星链','GCAT 载荷 R+D','另计附着再入','再计着陆','R+D 加辅助编号']:['SATCAT payload IMP','Include payload landings','Include rocket bodies','All IMP classes','Payload IMP without Starlink','GCAT payload R+D','Include attached returns','Also include landings','R+D with auxiliary IDs'];
 table('compare',cn?['定义','此前','2023 年起','近期占比']:['Definition','Earlier','Since 2023','Recent'],keys.map((k,i)=>{let r=data.definitions[k];return [labels[i],num(r.prior),num(r.recent),pct(r.recent_percent)]}),[0,5]);
 txt('boundary','The two catalogs use different classifications and share underlying information. Among earlier SATCAT impact records, 948 match a GCAT landing by numeric ID. The counts describe catalog entries. They do not establish a complete history of physical reentries.','两套目录的分类不同，底层资料也有重叠。SATCAT 早期 IMP 记录有 948 条按数字编号对应到 GCAT 的着陆记录。这些统计描述的是入册对象，无法据此还原全部实际再入事件。');
 txt('explain','SATCAT uses EA, PAY and IMP with a decay date. GCAT uses Earth, types beginning with P, S identifiers and a final recorded R or D phase, including later events. The 2023 split emerged during exploration. Dates can be revised. This analysis does not estimate risk or establish cause.','SATCAT 筛选 EA、PAY、IMP 和非空衰减日期。GCAT 筛选 Earth、以 P 开头的类型、S 编号以及以 R 或 D 结束的阶段，包括后续事件。2023 年分界来自探索性分析。记录日期可能修订。这些结果不用于估算风险或判断成因。');
 txt('attribution','Independent review · 21 December 2026 UTC. Satellite catalog courtesy of CelesTrak. DODGE releases by Gautam Khosla. Data from J. McDowell, planet4589.org, © 2020–2026, CC BY 4.0. Counts, grouping and charts are derived here.','独立分析 · 2026 年 12 月 21 日 UTC。卫星目录来自 CelesTrak。历史档案来自 Gautam Khosla 的 DODGE。GCAT 数据来自 J. McDowell，planet4589.org，© 2020–2026，CC BY 4.0。统计分组及图表由本项研究生成。');
}
$('end').max=data.dates.length-1;$('end').value=data.dates.findIndex(x=>x.date==='2026-12-02');$('end').oninput=move;
$('lang').onclick=()=>{cn=!cn;init()};init();
