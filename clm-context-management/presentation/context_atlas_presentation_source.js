const pptxgen = require('pptxgenjs');
const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'OpenAI';
pptx.subject = 'ML Systems midterm: From RAG to Context Language Models';
pptx.title = 'From RAG to Context Language Models — Building the Context Runtime for Long-Horizon Agents';
pptx.company = 'Context Atlas';
pptx.lang = 'en-US';
pptx.theme = {
  headFontFace: 'Inter', bodyFontFace: 'Inter', lang: 'en-US'
};
pptx.defineSlideMaster({
  title: 'CONTEXT_ATLAS', background: { color: 'FAF7F2' },
  objects: [
    { rect: { x: 0.52, y: 0.26, w: 0.12, h: 0.12, line: { color: 'C49A6C', transparency: 100 }, fill: { color: 'C49A6C' } } },
  ],
  slideNumber: { x: 12.25, y: 7.14, color: '756B62', fontFace: 'IBM Plex Mono', fontSize: 8 }
});
pptx.defineLayout({ name: 'WIDE_ATLAS', width: 13.333, height: 7.5 });
pptx.layout = 'WIDE_ATLAS';
pptx.margin = 0;
pptx.lang = 'en-US';
pptx.theme = { headFontFace: 'Inter', bodyFontFace: 'Inter', lang: 'en-US' };
pptx.author = 'OpenAI';
pptx.subject = 'ML Systems presentation';
pptx.title = 'From RAG to Context Language Models — Critical Systems Analysis';
pptx.company = 'Context Atlas';
pptx.defineSlideMaster({
  title: 'ATLAS_LIGHT', background: { color: 'FAF7F2' },
  objects: [
    { line: { x: 0.55, y: 0.28, w: 0.15, h: 0, line: { color: 'C49A6C', width: 3 } } },
  ],
  // Slide numbers are added by the header helper for consistent positioning.
});

const C = {
  bg:'FAF7F2', surface:'FFFFFF', ochre:'C49A6C', sand:'E8DCCB', ink:'332F2B',
  blue:'426A8C', bluePale:'E5EDF4', teal:'397F78', tealPale:'DCECE8',
  violet:'8973A8', violetPale:'E5DDF0', sage:'64865B', sagePale:'E5EDDF',
  coral:'C15D4B', coralPale:'F4E1DC', dark:'172B38', darkText:'F9F7F2', muted:'756B62',
  gray:'B6ADA4', pale:'F4EFE7'
};
const W=13.333,H=7.5;
const SH=pptx.ShapeType;
function addText(slide, text, x, y, w, h, opts={}) {
  const base = { x,y,w,h, fontFace: opts.mono?'IBM Plex Mono':'Inter', fontSize: opts.size||16,
    color: opts.color||C.ink, margin: opts.margin===undefined?0:opts.margin,
    breakLine: false, fit:'shrink', valign: opts.valign||'mid', align:opts.align||'left',
    bold:!!opts.bold, italic:!!opts.italic, charSpacing:opts.charSpacing||0,
    paraSpaceAfterPt: opts.paraSpaceAfterPt||0, bullet: opts.bullet,
    transparency: opts.transparency||0, isTextBox:true, lineSpacingMultiple:1.0,
    hyperlink: opts.hyperlink,
  };
  if (opts.rotate!==undefined) base.vert=opts.rotate;
  slide.addText(text, base);
}
function rect(slide,x,y,w,h,fill=C.surface,line=C.sand,opts={}){
  slide.addShape(opts.round===false?SH.rect:SH.roundRect,{x,y,w,h,rectRadius:opts.radius||0.08,
    fill:{color:fill,transparency:opts.transparency||0},
    line:{color:line, width:opts.lineWidth===undefined?1:opts.lineWidth, transparency:opts.lineTransparency||0,
      dashType:opts.dash||'solid'}});
}
function line(slide,x1,y1,x2,y2,color=C.sand,width=1,dash='solid',beginArrowType,endArrowType){
  slide.addShape(SH.line,{x:x1,y:y1,w:x2-x1,h:y2-y1,line:{color,width,dashType:dash,beginArrowType,endArrowType}});
}
function pill(slide, text, x,y,w, fill, color=C.ink){
  rect(slide,x,y,w,0.28,fill,fill,{lineWidth:0.5});
  addText(slide,text,x+0.06,y+0.005,w-0.12,0.26,{size:8,color,bold:true,align:'center'});
}

const EPISTEMIC = {
  2:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  3:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  4:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  5:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  6:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  7:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  8:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  9:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  10:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  11:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  12:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  13:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  14:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  15:['SOURCE-BACKED FACT','DCECE8','397F78'],
  16:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  17:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  18:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  19:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  20:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  22:['PAPER MECHANISM','E5EDF4','426A8C'],
  23:['PAPER MECHANISM','E5EDF4','426A8C'],
  24:['PAPER MECHANISM','E5EDF4','426A8C'],
  25:['PAPER EVALUATION','E5EDF4','426A8C'],
  26:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  27:['PAPER EVALUATION','E5EDF4','426A8C'],
  28:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  29:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  30:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  31:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  32:['PAPER CLAIM / RESULT','E5EDF4','426A8C'],
  33:['AUTHOR-ACKNOWLEDGED LIMITATION','E5DDF0','8973A8'],
  34:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  35:['PROPOSAL / OPEN QUESTION','F4E1DC','C15D4B'],
  36:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  37:['AUTHOR-ACKNOWLEDGED LIMITATION','E5DDF0','8973A8'],
  38:['AUTHOR-ACKNOWLEDGED LIMITATION','E5DDF0','8973A8'],
  39:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  40:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  41:['PRESENTER ANALYSIS','F4EFE7','9E7447'],
  42:['AUTHOR-ACKNOWLEDGED RISK','E5DDF0','8973A8'],
  43:['PRESENTER SYNTHESIS','E8DCCB','332F2B'],
  44:['PRESENTER SYNTHESIS','E8DCCB','332F2B'],
  46:['SOURCE-BACKED REFERENCES','E5EDF4','426A8C'],
  47:['SOURCE-BACKED REFERENCES','E5EDF4','426A8C'],
};

function header(slide, section, title, num, opts={}){
  let dark=!!opts.dark;
  if(!opts.noBg) slide.background={color:dark?C.dark:C.bg};
  addText(slide, section.toUpperCase(),0.62,0.25,6.6,0.22,{size:8,color:dark?'A6C9C5':C.teal,bold:true,charSpacing:1.2});
  const epi=EPISTEMIC[num];
  if(epi){ const badgeW=Math.min(3.0,Math.max(1.35,epi[0].length*0.073+0.34)); pill(slide,epi[0],12.70-badgeW,0.20,badgeW,epi[1],epi[2]); }
  addText(slide,title,0.62,0.52,12.05,0.5,{size:opts.titleSize||26,color:dark?C.darkText:C.ink,bold:true});
  line(slide,0.62,1.12,12.72,1.12,dark?'47606D':C.sand,0.8);
  if(opts.subtitle) addText(slide,opts.subtitle,0.64,1.18,12.0,0.34,{size:12,color:dark?'D5E0E5':C.muted});
  addText(slide,String(num).padStart(2,'0'),12.20,7.13,0.45,0.18,{size:8,color:dark?'A6C9C5':C.muted,mono:true,align:'right'});
  addText(slide,'CONTEXT ATLAS',0.62,7.12,1.8,0.18,{size:7.5,color:dark?'A6C9C5':C.muted,bold:true,charSpacing:1});
}
function source(slide, txt, dark=false){
  addText(slide,txt,2.20,7.095,9.45,0.22,{size:7.5,color:dark?'CED9DD':C.muted,align:'center'});
}
function takeaway(slide, text, y=6.56, dark=false){
  rect(slide,0.64,y,12.05,0.45,dark?'233D4B':'F0E6D8',dark?'47606D':C.sand,{lineWidth:0.7});
  addText(slide,text,0.84,y+0.03,11.65,0.38,{size:13,color:dark?C.darkText:C.ink,bold:true,align:'center'});
}
function panel(slide,x,y,w,h,title,body,opts={}){
  rect(slide,x,y,w,h,opts.fill||C.surface,opts.line||C.sand,{lineWidth:opts.lineWidth||1});
  if(title) addText(slide,title,x+0.18,y+0.13,w-0.36,0.33,{size:opts.titleSize||14,color:opts.titleColor||C.ink,bold:true});
  if(body) addText(slide,body,x+0.18,y+0.52,w-0.36,h-0.62,{size:opts.bodySize||12,color:opts.bodyColor||C.ink,valign:'top'});
}
function bulletList(slide, items, x,y,w,h, opts={}){
  const gap=opts.gap||0.55; const size=opts.size||15;
  let yy=y;
  items.forEach((it,i)=>{
    const title=typeof it==='string'?it:it.title;
    const desc=typeof it==='string'?'':it.desc;
    slide.addShape(SH.ellipse,{x:x,y:yy+0.075,w:0.12,h:0.12,fill:{color:opts.bulletColor||C.ochre},line:{color:opts.bulletColor||C.ochre,transparency:100}});
    addText(slide,title,x+0.25,yy,w-0.28,desc?0.27:0.38,{size,color:opts.color||C.ink,bold:!!desc,valign:'top'});
    if(desc) addText(slide,desc,x+0.25,yy+0.30,w-0.28,0.34,{size:size-2,color:opts.descColor||C.muted,valign:'top'});
    yy += gap;
  });
}
function placeholder(slide,x,y,w,h,kind,filename,desc,opts={}){
  const dark=!!opts.dark;
  const fill=dark?'203844':'F8F3EB'; const stroke=dark?'63808A':C.ochre;
  rect(slide,x,y,w,h,fill,stroke,{lineWidth:1.2,dash:'dash',radius:0.12});
  const tagColor=dark?'A6C9C5':C.ochre;
  pill(slide,kind.toUpperCase(),x+0.18,y+0.16,Math.min(1.75,0.6+kind.length*0.06),dark?'2A4B58':'E8DCCB',dark?C.darkText:C.ink);
  // abstract file pictogram
  const ix=x+w/2-0.22, iy=y+h/2-0.72;
  rect(slide,ix,iy,0.44,0.5,dark?'2A4B58':'FFFFFF',tagColor,{lineWidth:1.2,radius:0.02});
  line(slide,ix+0.09,iy+0.17,ix+0.35,iy+0.17,tagColor,1.1);
  line(slide,ix+0.09,iy+0.26,ix+0.35,iy+0.26,tagColor,1.1);
  line(slide,ix+0.09,iy+0.35,ix+0.29,iy+0.35,tagColor,1.1);
  addText(slide,'DROP ASSET HERE',x+0.2,y+h/2-0.10,w-0.4,0.28,{size:14,color:dark?C.darkText:C.ink,bold:true,align:'center'});
  addText(slide,filename,x+0.22,y+h/2+0.24,w-0.44,0.42,{size:9.5,color:dark?'A6C9C5':C.teal,mono:true,align:'center'});
  addText(slide,desc,x+0.24,y+h-0.66,w-0.48,0.48,{size:9,color:dark?'CED9DD':C.muted,align:'center',valign:'mid'});
}
function notes(slide, script){ slide.addNotes(script); }
function newSlide(section,title,num,opts={}){
  const s=pptx.addSlide('ATLAS_LIGHT');
  header(s,section,title,num,opts);
  return s;
}
function block(slide,text,x,y,w,h,fill,stroke,color=C.ink,size=12,bold=true,mono=false){
  rect(slide,x,y,w,h,fill,stroke,{lineWidth:1});
  addText(slide,text,x+0.08,y+0.04,w-0.16,h-0.08,{size,color,bold,mono,align:'center'});
}
function smallLabel(slide,text,x,y,w,color=C.muted){ addText(slide,text,x,y,w,0.25,{size:9,color,bold:true,charSpacing:0.5}); }

// slide 1
{
 const s=pptx.addSlide(); s.background={color:C.bg};
 rect(s,9.1,0.0,4.25,7.5,C.pale,C.pale,{round:false,lineWidth:0});
 // stacked context-document motif
 rect(s,9.7,1.22,2.45,3.35,'F3E7D8',C.sand,{lineWidth:1.2});
 rect(s,9.95,1.0,2.45,3.35,C.surface,C.ochre,{lineWidth:1.2});
 addText(s,'context.md',10.22,1.28,1.9,0.3,{size:12,mono:true,color:C.teal,bold:true});
 ['SYSTEM: agent','OBS: retrieved docs','FINDING: useful evidence','NEXT: inspect result'].forEach((t,i)=>{
   addText(s,t,10.22,1.85+i*0.48,1.95,0.32,{size:9.5,mono:true,color:[C.blue,C.ochre,C.teal,C.violet][i]});
   line(s,10.2,2.22+i*0.48,12.12,2.22+i*0.48,C.sand,0.65);
 });
 pill(s,'ML SYSTEMS · MIDTERM',0.74,0.72,2.35,C.sand,C.ink);
 addText(s,'From RAG to\nContext Language Models',0.74,1.55,7.9,1.65,{size:35,color:C.ink,bold:true,valign:'mid'});
 addText(s,'Building the context runtime for long-horizon agents',0.78,3.42,7.5,0.5,{size:18,color:C.blue});
 line(s,0.78,4.23,7.8,4.23,C.ochre,2);
 addText(s,'Who decides what the model should remember?',0.78,4.55,7.4,0.65,{size:20,color:C.ink,bold:true});
 addText(s,'ML Systems · October 2026',0.78,6.68,4.2,0.28,{size:10,color:C.muted});
 addText(s,'01',12.20,7.13,0.45,0.18,{size:8,color:C.muted,mono:true,align:'right'});
 notes(s,'This presentation examines context management as an ML systems problem. I will start with retrieval and memory systems, then look at how agents execute more complex stateful programs. The central paper, Context Language Models, proposes a different allocation of responsibility: instead of relying entirely on an external harness to manage context, the model itself can directly modify its context. I want to examine both the proposal and the systems consequences.');
}
// slide 2
{
 const s=newSlide('Act I · The context problem','A task is longer than a prompt',2,{subtitle:'Long-horizon agents accumulate state with every tool call and inference step.'});
 panel(s,0.72,1.68,3.1,4.5,'A typical trajectory','Investigate a codebase\n↓\nRead documentation\n↓\nRun experiments\n↓\nInspect logs\n↓\nRevise implementation',{line:C.sand,bodySize:13});
 placeholder(s,4.12,1.63,8.45,4.65,'Manim animation','ContextAccumulationScene · slide 2','Insert rendered animation or representative frame. Show observations accumulating in context, then selectively compacting redundant detail.');
 takeaway(s,'What should survive into the next inference step?');
 notes(s,'Consider an agent performing a codebase migration. The task may require hundreds of model calls, tool invocations, test runs, and observations. Each step produces information that could influence a future decision, but much of it eventually becomes redundant. The system must decide what to retain, what to summarize, what to retrieve again, and what can be discarded. This is not the same as writing a good initial prompt. It is the problem of maintaining useful state throughout an evolving computation.');
}
// slide 3
{
 const s=newSlide('Act I · The context problem','The context window is not memory',3,{subtitle:'More available context does not guarantee that relevant information will be used effectively.'});
 panel(s,0.72,1.72,4.05,4.5,'Lost in the Middle',['Performance can depend on evidence position.','More retrieved text can add noise.','Capacity and effective utilization are different.'].join('\n\n'),{line:C.sand,bodySize:14});
 placeholder(s,5.05,1.62,7.52,4.62,'Paper figure','Lost in the Middle · Figure 1','Crop the relevant original plot from Liu et al. Preserve axes, legend, and benchmark labels; cite in-slide.');
 takeaway(s,'Context capacity ≠ context utilization');
 source(s,'Liu et al., TACL 2024 · https://aclanthology.org/2024.tacl-1.9/');
 notes(s,'The first motivation is that context capacity and context utilization are different properties. In Lost in the Middle, Liu and colleagues evaluate long-context models on multi-document question answering and key-value retrieval. Performance can degrade when relevant evidence is moved into the middle of a long input, even when the information remains present. This is not evidence that every model always follows exactly the same curve, but it demonstrates that increasing the context limit alone does not solve the problem. We need to care about which information enters the context, where it appears, and how the model uses it.');
}
// slide 4
{
 const s=newSlide('Act I · The context problem','How do we make ML computation scale?',4,{subtitle:'What exactly are we scaling?'});
 // static fallback comparison remains editable; replace/cover with Manim video if desired
 panel(s,0.72,1.7,5.75,4.55,'CLASSICAL ML','Scale the computation\n\nDataset → Model → Inference\n\nBatching · Parallelism · Throughput · Memory',{line:C.sand,titleColor:C.blue,bodySize:15});
 panel(s,6.78,1.7,5.78,4.55,'AGENTIC SYSTEMS','Scale stateful computation\n\nLLM → Tools / observations → Evolving state ↺\n\nContext · Memory · Control flow · Persistence',{line:C.ochre,titleColor:C.teal,bodySize:15});
 rect(s,0.9,5.08,5.4,0.58,C.bluePale,C.bluePale); addText(s,'One model computation',1.08,5.15,5.05,0.42,{size:13,color:C.blue,bold:true,align:'center'});
 rect(s,6.96,5.08,5.42,0.58,C.tealPale,C.tealPale); addText(s,'A long-running stateful program',7.14,5.15,5.05,0.42,{size:13,color:C.teal,bold:true,align:'center'});
 pill(s,'OPTIONAL REPLACEMENT: ScalingComparisonScene',4.05,6.32,5.15,C.sand,C.ink);
 takeaway(s,'We are scaling not just inference, but state management across inference.',6.32);
 notes(s,'Most ML systems discussions begin with computation: how to train or serve a larger model, increase throughput, or reduce memory consumption. Those problems remain important here. But an agent introduces a larger unit of computation. It may perform retrieval, call tools, execute code, inspect results, and repeat that process hundreds of times. The output of one inference changes the state available to the next. So the question becomes: what exactly are we scaling? We are scaling a stateful program that repeatedly invokes a model, not just a single model invocation. This is supported by the structured-program perspective in SGLang (Zheng et al., NeurIPS 2024, https://proceedings.neurips.cc/paper_files/paper/2024/hash/724be4472168f31ba1c9ac630f15dec8-Abstract-Conference.html) and by agent workflow patterns that combine model calls, tools, routing, orchestration, and evaluation (Anthropic, Building Effective Agents, https://www.anthropic.com/engineering/building-effective-agents). The scaling distinction is my synthesis of those mechanisms, not a claim that classical ML is always stateless.');
}
// slide 5
{
 const s=newSlide('Act I · The context problem','Context has three budgets',5,{subtitle:'The same design can improve one budget while making another worse.'});
 panel(s,0.72,1.78,3.85,4.15,'01 · INFORMATION','Relevance\nCompleteness\nNoise\n\nWhat should the model know now?',{line:C.teal, titleColor:C.teal, bodySize:15,fill:C.surface});
 panel(s,4.74,1.78,3.85,4.15,'02 · INFERENCE','Prefill computation\nKV-cache memory\nLatency\n\nHow expensive is the context?',{line:C.blue,titleColor:C.blue,bodySize:15,fill:C.surface});
 panel(s,8.76,1.78,3.85,4.15,'03 · CONTROL','Who selects context?\nWhen is state updated?\nWho may modify it?\n\nWhere does the policy live?',{line:C.ochre,titleColor:C.ochre,bodySize:15,fill:C.surface});
 takeaway(s,'The best context is not necessarily the largest context.');
 notes(s,'These constraints are related, but they are not identical. The information budget concerns whether the model sees the right evidence. The inference budget concerns the computation and memory required to process that evidence. The control budget concerns who decides which information to include and when to update it. A summarizer may reduce tokens but accidentally discard a critical fact; long-context utilization issues motivate this concern (Liu et al., Lost in the Middle, 2024). Retrieval may improve grounding while adding input tokens and latency, as the RAG design makes explicit (Lewis et al., 2020). Prefix caching and PagedAttention show that compute reuse and cache memory form another distinct dimension. The next slide organizes the design decisions into what information is available, how it is transformed, and where the control boundary resides.');
}
// slide 6 — Three dimensions of context
{
 const s=newSlide('Act I · The context problem','Three dimensions of context',6,{subtitle:'A presenter-defined framework for separating information, policy, and control.'});
 const cards=[
  {x:0.72, color:C.teal, fill:C.tealPale, tag:'WHAT?', title:'INFORMATION', body:'What facts, observations, and procedures should be available?\n\nRAG · Memory · Skills'},
  {x:4.79, color:C.violet, fill:C.violetPale, tag:'HOW?', title:'POLICY', body:'How should context be selected, edited, compressed, or retrieved?\n\nRLM · Compaction · CLM'},
  {x:8.86, color:C.blue, fill:C.bluePale, tag:'WHERE?', title:'CONTROL', body:'Which component owns context updates, execution, and enforcement?\n\nHarness · CLM · Runtime'}
 ];
 cards.forEach(c=>{
   rect(s,c.x,1.8,3.75,3.9,C.surface,c.color,{lineWidth:1.2});
   pill(s,c.tag,c.x+0.18,1.99,0.72,c.fill,c.color);
   addText(s,c.title,c.x+0.18,2.44,3.36,0.36,{size:15,color:c.color,bold:true});
   line(s,c.x+0.18,2.92,c.x+3.56,2.92,C.sand,0.9);
   addText(s,c.body,c.x+0.18,3.14,3.37,1.95,{size:13,color:C.ink,valign:'top'});
 });
 takeaway(s,'These dimensions interact, but they are not the same design decision.',6.08);
 addText(s,'Presenter framework · not a taxonomy asserted by any single paper',1.4,6.62,10.5,0.22,{size:8.5,color:C.muted,italic:true,align:'center'});
 notes(s,'I will use three dimensions to organize the papers, and I want to be explicit that this is my synthesis rather than a taxonomy claimed by one source. Information asks what facts, observations, and procedures should be available. Policy asks how to select, compress, edit, or retrieve them. Control asks which component owns those operations and where enforcement lives. RAG, memory, and skills primarily supply information. RLM, compaction, and CLM concern different ways of deciding what to inspect or how to transform context. Harnesses, CLMs, and serving runtimes determine where control resides. The distinction will be useful later when we separate a context policy from its execution cost.');
}
// slide 7
{
 const s=newSlide('Act I · The context problem','Treat context as a working set',7,{subtitle:'Operating systems offer a useful abstraction for reasoning about limited active state.'});
 const rows=[['CPU','LLM inference',C.bluePale,C.blue],['Working set','Live context',C.tealPale,C.teal],['RAM / disk','Fast / persistent memory',C.violetPale,C.violet],['Page replacement','Context selection / eviction',C.sand,C.ochre],['Process state','Agent state',C.pale,C.muted],['System calls','Tool calls',C.sand,C.ochre],['Runtime / scheduler','Agent harness',C.bluePale,C.blue]];
 addText(s,'COMPUTER SYSTEMS',1.12,1.65,4.5,0.3,{size:10,color:C.muted,bold:true,charSpacing:0.7});
 addText(s,'AGENT SYSTEMS',7.45,1.65,4.5,0.3,{size:10,color:C.muted,bold:true,charSpacing:0.7});
 rows.forEach((r,i)=>{
   let y=2.02+i*0.56;
   block(s,r[0],0.9,y,4.45,0.43,r[2],r[3],C.ink,12,true);
   line(s,5.45,y+0.21,7.35,y+0.21,C.sand,1.1,'dash');
   block(s,r[1],7.45,y,4.85,0.43,r[2],r[3],C.ink,12,true);
 });
 takeaway(s,'Analogy, not architectural equivalence.');
 notes(s,'The useful analogy is operating-system memory management. A process cannot keep every item on fast memory, so the system manages a working set and moves information between memory tiers. An agent has a similar problem: the live context is bounded, while relevant information may exist in conversation history, files, databases, or persistent memory. MemGPT explicitly borrows the virtual-memory metaphor for LLM context (Packer et al., https://arxiv.org/abs/2310.08560), while PagedAttention applies paging ideas to KV-cache allocation (Kwon et al., https://arxiv.org/abs/2309.06180). The broader table here is my organizing analogy, not a claim that the mechanisms are identical. Tokens are not interchangeable bytes, and language-model attention does not behave exactly like a CPU accessing RAM.');
}
// slide 8
{
 const s=newSlide('Act II · Systems around the model','RAG separates model parameters from external knowledge',8,{subtitle:'Retrieve potentially relevant information rather than placing all knowledge in the prompt.'});
 placeholder(s,0.72,1.66,8.02,4.7,'Mermaid diagram','02_rag_pipeline.mmd','Render the RAG pipeline from the collected Mermaid source. Prefer a horizontal layout: query → retriever / corpus → context assembly → LLM.');
 panel(s,8.98,1.8,3.55,2.0,'Retrieval','Which external information should be exposed?',{line:C.teal,titleColor:C.teal,bodySize:13});
 panel(s,8.98,4.02,3.55,2.0,'Generation','Use retrieved evidence to produce a response.',{line:C.blue,titleColor:C.blue,bodySize:13});
 takeaway(s,'RAG externalizes knowledge; it does not solve long-horizon state management.');
 source(s,'Lewis et al., NeurIPS 2020 · https://arxiv.org/abs/2005.11401');
 notes(s,'RAG is an early and important form of external context management. Instead of requiring the language model to rely entirely on information encoded in its parameters, the system retrieves passages from an external corpus and conditions generation on them. The retrieval and generation components solve different problems: retrieval determines which external information to expose, and the model uses that information to generate an answer. For this presentation, I am not going to review every RAG architecture. Its importance is that it establishes external context as a managed resource rather than something that must all reside inside the model.');
}
// slide 9
{
 const s=newSlide('Act II · Systems around the model','Knowledge is retrieved; state is maintained',9,{subtitle:'Long-running agents generate information that becomes useful because the computation continues.'});
 panel(s,0.75,1.75,5.65,4.25,'RAG · EXTERNAL KNOWLEDGE','Indexed corpus\nDocuments and facts\nQuery-dependent retrieval\n\nQuestion: which evidence is relevant now?',{line:C.teal,titleColor:C.teal,bodySize:15});
 panel(s,6.82,1.75,5.65,4.25,'AGENT · EVOLVING STATE','Plans and intermediate results\nTool observations and changed files\nFailed hypotheses and open tasks\n\nQuestion: what state must be preserved?',{line:C.violet,titleColor:C.violet,bodySize:15});
 line(s,6.52,2.25,6.52,5.45,C.ochre,1.5,'dash');
 takeaway(s,'Retrieving knowledge and maintaining computation state are different problems.');
 notes(s,'A long-running agent has another requirement. It must maintain the state of its own computation: which hypotheses failed, what experiments succeeded, which files changed, and which decisions remain open. That information is not necessarily a fixed knowledge base. Some of it is generated during execution and becomes useful only because the task continues. So we should distinguish external knowledge retrieval from management of evolving agent state. This leads directly to memory systems.');
}
// slide 10
{
 const s=newSlide('Act II · Systems around the model','MemGPT treats limited context like a memory hierarchy',10,{subtitle:'The model need not hold everything at once; it needs access to a useful working set.'});
 placeholder(s,0.72,1.64,7.85,4.7,'Manim animation','VirtualMemoryScene · slide 10','Insert animation showing information moved out of live context and retrieved back when needed.');
 panel(s,8.82,1.86,3.7,1.24,'Live context','Bounded active state',{line:C.teal,titleColor:C.teal,bodySize:12});
 panel(s,8.82,3.35,3.7,1.24,'Memory actions','Retrieve · offload · update',{line:C.ochre,titleColor:C.ochre,bodySize:12});
 panel(s,8.82,4.84,3.7,1.24,'External memory','Details beyond the window',{line:C.violet,titleColor:C.violet,bodySize:12});
 takeaway(s,'Memory hierarchy is a system abstraction, not a larger context window.');
 source(s,'Packer et al., MemGPT (2023) · https://arxiv.org/abs/2310.08560');
 notes(s,'MemGPT makes the OS analogy explicit. It introduces virtual context management inspired by hierarchical memory systems: the model has a limited active context, while additional information resides in external memory and can be brought in or moved out through explicit actions. This is more powerful than simple truncation because the system attempts to preserve continuity across long interactions. The central idea is not that external memory becomes equivalent to model context. Rather, the system uses operations to decide which information becomes active. We can think of this as a first attempt at a memory manager for a language-model process.');
}
// slide 11
{
 const s=newSlide('Act II · Systems around the model','Memory can be organized into multiple timescales',11,{subtitle:'Storage, updating, retrieval, and generation work together across a memory hierarchy.'});
 placeholder(s,0.72,1.62,7.35,4.7,'Mermaid diagram','05_memoryos_hierarchy.mmd','Render three tiers: short-term → mid-term → long-term memory, plus retrieval back into current context.');
 panel(s,8.32,1.72,4.18,1.25,'Semantic','Facts and relationships',{line:C.blue,titleColor:C.blue,bodySize:12});
 panel(s,8.32,3.18,4.18,1.25,'Episodic','Events and interactions',{line:C.violet,titleColor:C.violet,bodySize:12});
 panel(s,8.32,4.64,4.18,1.25,'Procedural','How to perform a task',{line:C.ochre,titleColor:C.ochre,bodySize:12});
 takeaway(s,'Memory type and memory timescale are orthogonal distinctions.');
 source(s,'MemoryOS · EMNLP 2025 · https://aclanthology.org/2025.emnlp-main.1318/');
 notes(s,'MemoryOS develops the memory-hierarchy idea further, with short-, mid-, and long-term personal memory and explicit storage, updating, retrieval, and generation components. The second distinction on this slide is orthogonal: semantic memory stores facts, episodic memory records events or experiences, and procedural memory captures how to perform a task. These are useful categories, but they are not interchangeable architectural layers. A long-term store might contain all three types. The systems question is how information is updated, consolidated, retrieved, and made available to the active model context.');
}
// slide 12
{
 const s=newSlide('Act II · Systems around the model','Memory requires a policy',12,{subtitle:'Under context pressure, a system must choose which information to preserve and how.'});
 const opts=[['RETAIN','Keep exact, high-value information',C.tealPale,C.teal],['SUMMARIZE','Compress repeated or low-value history',C.bluePale,C.blue],['OFFLOAD','Move detail out; preserve a reference',C.violetPale,C.violet],['EVICT','Remove state no longer worth keeping',C.coralPale,C.coral],['RETRIEVE','Recover detail if it becomes relevant',C.sand,C.ochre]];
 opts.forEach((o,i)=>{const col=i%3,row=Math.floor(i/3); const x=0.82+col*4.13, y=1.8+row*1.72; panel(s,x,y,3.75,1.37,o[0],o[1],{line:o[3],titleColor:o[3],bodySize:11.5,titleSize:12});});
 takeaway(s,'Who defines the policy: the harness, the model, or both?');
 notes(s,'Once we have a memory hierarchy, we need a replacement and update policy. Summarization can compress a history but may destroy exact information. Offloading can preserve detailed logs but creates retrieval overhead. Eviction saves context space but risks losing something needed later. An overly aggressive retrieval strategy can waste time searching for information the model previously knew. Traditionally, engineers decide these policies or supply fixed tools to the agent. This is the question that the next family of work begins to change: how much responsibility should the model have for deciding how its own context is managed?');
}
// slide 13
{
 const s=newSlide('Act II · Systems around the model','Context-management autonomy is increasing',13,{subtitle:'The key difference is who chooses the transformation and how constrained the action space is.'});
 const stages=[['FIXED POLICY','Harness chooses when to compact',C.bluePale,C.blue],['MODEL-TRIGGERED ACTIONS','Model chooses among predefined tools',C.sand,C.ochre],['MODEL-CONTROLLED CONTEXT','Model can modify the context representation',C.tealPale,C.teal]];
 stages.forEach((st,i)=>{
   const x=0.8+i*4.18;
   panel(s,x,2.1,3.75,2.4,st[0],st[1],{line:st[3],titleColor:st[3],bodySize:14,titleSize:12});
   if(i<2){line(s,x+3.77,3.28,x+4.1,3.28,C.ochre,1.8,'solid',undefined,'triangle');}
 });
 addText(s,'Research family: compaction · context folding · action-based management · CLM',0.98,5.15,11.5,0.5,{size:13,color:C.muted,align:'center'});
 takeaway(s,'This is a conceptual spectrum, not a strict chronology of every method.');
 notes(s,'We can view context-management approaches along an autonomy spectrum. At one end, the harness compacts the history at a fixed threshold or follows a hand-designed policy. More recent methods let the model decide when to invoke operations such as compaction, offloading, or retrieval, but the available actions are still designed by humans. The CLM paper describes this progression and positions its contribution at the far end: the model receives broader control over the context representation itself. This is a useful way to organize the literature, but it is the paper’s framing of prior work—not evidence that every method forms a strict chronological ladder.');
}
// slide 14
{
 const s=newSlide('Act II · Systems around the model','Recursive Language Models inspect before loading',14,{subtitle:'A very large input can remain in an external environment while the model works on selected pieces.'});
 placeholder(s,0.72,1.65,7.7,4.55,'Mermaid diagram','08_rlm_external_input.mmd','Render a compact left-to-right flow: huge external input → REPL/environment → inspect snippets → recursive calls.');
 panel(s,8.72,1.83,3.8,1.65,'RLM asks','What should I inspect from the external input?',{line:C.blue,titleColor:C.blue,bodySize:13});
 panel(s,8.72,3.84,3.8,1.65,'CLM asks','What should the live context itself look like?',{line:C.teal,titleColor:C.teal,bodySize:13});
 takeaway(s,'External inspection and direct live-context transformation are different operations.');
 source(s,'Recursive Language Models · https://arxiv.org/abs/2512.24601');
 notes(s,'Recursive Language Models explore another way to handle oversized input. Instead of loading an enormous prompt into the model at once, the system treats it as an external environment that the model can inspect programmatically and recursively. This answers an important question: what should I read? But in the CLM paper’s framing, RLM does not fully address what should happen to the live context after material is retrieved. New observations can still be appended, causing that context to grow. This difference—external inspection versus direct context management—will matter when we reach CLM.');
}
// slide 15
{
 const s=newSlide('Act III · The execution runtime','The context manager needs interfaces to the outside world',15,{subtitle:'RAG, MCP, and Skills solve different parts of the context supply chain.'});
 panel(s,0.76,1.88,3.75,3.5,'RAG / EXTERNAL DATA','Where can relevant information be found?\n\nSearch and retrieval supply evidence.',{line:C.teal,titleColor:C.teal,bodySize:14});
 panel(s,4.79,1.88,3.75,3.5,'MCP / CAPABILITIES','What tools and external systems can I access?\n\nStandardized connections to tools and data.',{line:C.ochre,titleColor:C.ochre,bodySize:14});
 panel(s,8.82,1.88,3.75,3.5,'AGENT SKILLS / PROCEDURES','How do I perform this task?\n\nInstructions, scripts, and reusable resources.',{line:C.violet,titleColor:C.violet,bodySize:14});
 takeaway(s,'Acquisition, capability, and context management are distinct layers.');
 source(s,'MCP: modelcontextprotocol.io · Skills: agentskills.io');
 notes(s,'This is where current agent-system practice enters the picture. MCP provides a standardized way for AI applications to connect to external systems. Agent Skills package instructions, scripts, and resources that can be discovered and loaded when a task requires them. They solve different problems: MCP concerns access to capabilities and data, while Skills concern reusable procedural knowledge. Neither, by itself, solves the broader problem of deciding what should remain in the model\'s live context. They are sources of capabilities and information around the context manager. That distinction will remain important when we consider whether the management policy itself can become a model capability.');
}
// slide 16
{
 const s=newSlide('Act III · The execution runtime','An agent is a program, not a single model call',16,{subtitle:'The execution unit includes control flow, tools, observations, and state updates.'});
 panel(s,0.82,2.0,3.35,2.65,'CLASSICAL INFERENCE','Request\n↓\nModel\n↓\nResponse',{line:C.blue,titleColor:C.blue,bodySize:16});
 placeholder(s,4.55,1.62,8.0,4.65,'Mermaid diagram','10_agent_program.mmd','Render a compact stateful agent loop with inference, tool execution, observation and state update. Ensure loop arrow does not cross labels.');
 takeaway(s,'Once the application is a program, it needs an execution runtime.');
 notes(s,'Once an application operates through repeated inference and tool execution, we have something closer to a program than a single model request. It has control flow, intermediate state, dependencies, and potentially parallel tasks. Sequential execution is simple but can accumulate latency. Parallel workers can reduce wall-clock time but introduce synchronization and coordination overhead. An orchestrator can decompose work, but that orchestration itself consumes inference and state. This is why multi-step agent applications need more than a model endpoint: they need an execution runtime.');
}
// slide 17
{
 const s=newSlide('Act III · The execution runtime','SGLang: efficiently execute LLM programs',17,{subtitle:'A frontend abstraction and runtime optimize multi-call programs with control flow and structured outputs.'});
 placeholder(s,0.72,1.66,7.95,4.65,'Paper figure','SGLang · Figure 1 (frontend / interpreter / runtime)','Crop the original architecture figure. Preserve labels. Add your own callouts outside the figure rather than editing its contents.');
 panel(s,8.95,1.78,3.55,1.72,'PROGRAMMING ABSTRACTION','Generation primitives\nControl flow\nExplicit parallelism',{line:C.blue,titleColor:C.blue,bodySize:12});
 panel(s,8.95,3.82,3.55,1.72,'RUNTIME OPTIMIZATION','RadixAttention\nKV-cache reuse\nStructured decoding',{line:C.sage,titleColor:C.sage,bodySize:12});
 takeaway(s,'Once LLM applications become programs, both interface and runtime matter.');
 source(s,'Zheng et al., NeurIPS 2024 · proceedings.neurips.cc');
 notes(s,'SGLang is the systems backbone for this part of the presentation. Its starting observation is that complex LLM applications involve multiple generation calls, control flow, structured inputs and outputs, and parallelism. SGLang provides a frontend for expressing these programs and a runtime to execute them efficiently. RadixAttention exploits common prefixes to reuse KV-cache state, while the runtime also optimizes structured decoding. The paper reports up to 6.4-times higher throughput than the compared systems on its evaluated workloads; that is a workload-specific result, not a universal speedup guarantee. The key point is architectural: once LLM applications become programs, both the programming interface and the execution runtime matter.');
}
// slide 18
{
 const s=newSlide('Act III · The execution runtime','The KV cache is a memory-management problem',18,{subtitle:'Reusing prior attention states avoids recomputing already processed tokens.'});
 placeholder(s,0.72,1.64,7.7,4.7,'Paper figure','PagedAttention · Figure 5 (logical → physical KV blocks)','Use the block-mapping figure that illustrates non-contiguous physical KV blocks; avoid substituting the overview figure by mistake.');
 panel(s,8.72,1.82,3.8,1.62,'CONTEXT MANAGEMENT','Which information should the model see?',{line:C.teal,titleColor:C.teal,bodySize:13});
 panel(s,8.72,3.78,3.8,1.62,'KV-CACHE MANAGEMENT','How can prior inference computation be reused?',{line:C.sage,titleColor:C.sage,bodySize:13});
 takeaway(s,'Semantic context selection and cache allocation are different problems.');
 source(s,'Kwon et al., SOSP 2023 · https://arxiv.org/abs/2309.06180');
 notes(s,'The KV cache stores key and value representations computed for tokens already processed by a Transformer. During autoregressive generation, reusing these states avoids recomputing the entire prior sequence at every step. The PagedAttention paper brings operating-system-inspired paging to cache management: the KV cache grows dynamically, so allocating it as one contiguous region can waste memory through fragmentation and duplication. PagedAttention organizes cache allocation in blocks and enables sharing, allowing larger batches and better memory use. This is a different problem from selecting the right semantic information. It concerns how inference computation is stored and reused.');
}
// slide 19
{
 const s=newSlide('Act III · The execution runtime','Prefix caching has a structural assumption',19,{subtitle:'Appended input reuses a prefix; a middle edit changes the reuse boundary.'});
 placeholder(s,0.72,1.62,8.05,4.7,'Manim animation','PrefixCacheScene · slide 19','Insert the sequence-block animation showing prefix hits and a middle edit.');
 panel(s,8.98,1.82,3.48,1.68,'APPEND','Reuse matching prefix; prefill new suffix.',{line:C.sage,titleColor:C.sage,bodySize:12});
 panel(s,8.98,3.82,3.48,1.68,'MIDDLE EDIT','Suffix may require re-prefilling after mismatch.',{line:C.coral,titleColor:C.coral,bodySize:12});
 takeaway(s,'A context edit may be semantically useful but computationally expensive.');
 notes(s,'Prefix caching works naturally when new input extends an existing prefix. The serving system can reuse cached states for the matching prefix and process the new suffix. But imagine changing an observation halfway through the context. The tokens that follow it are no longer part of the same input prefix. Standard prefix-cache logic cannot simply reuse all of those suffix states. It must re-prefill from the point of divergence. This limitation will become especially relevant for CLM, because unrestricted context editing can be valuable for the task while creating extra work for the serving system.');
}
// slide 20
{
 const s=newSlide('Act III · The execution runtime','CacheBlend: reuse context that is not one prefix',20,{subtitle:'Retrieved chunks can have reusable KV states even when they do not form a common prefix.'});
 placeholder(s,0.72,1.62,7.7,4.7,'Manim animation','CacheBlendScene · slide 20','Insert animation of several cached chunks, selective recomputation, and the newly assembled context.');
 panel(s,8.72,1.75,3.82,1.22,'−2.2–3.3× TTFT','Reported time-to-first-token reduction',{line:C.sage,titleColor:C.sage,bodySize:11.5});
 panel(s,8.72,3.22,3.82,1.22,'2.8–5× THROUGHPUT','Reported gain over full KV recomputation',{line:C.sage,titleColor:C.sage,bodySize:11.5});
 panel(s,8.72,4.69,3.82,1.22,'SELECTIVE RECOMPUTE','Reuse some cached chunks; recompute selected states.',{line:C.blue,titleColor:C.blue,bodySize:11.5});
 source(s,'CacheBlend · EuroSys 2025 · Microsoft Research publication page');
 notes(s,'CacheBlend addresses a related problem in RAG serving. Retrieved chunks may be reusable from previous requests but may not form one common input prefix. Their cached states also reflect interactions with preceding text, so simply concatenating cached representations is not necessarily equivalent to recomputing the full input. CacheBlend selectively recomputes some states while reusing other cached states. Its reported improvements are substantial in the paper\'s evaluated workloads. The broader lesson is that context construction and inference reuse interact: changing where information comes from or how it is arranged changes what a serving system can reuse.');
}
// slide 21
{
 const s=pptx.addSlide(); s.background={color:C.dark};
 addText(s,'A DIFFERENT MODEL–RUNTIME BOUNDARY',0.75,0.65,5.8,0.28,{size:9,color:'A6C9C5',bold:true,charSpacing:1.3});
 pill(s,'PAPER PROPOSAL',10.45,0.62,2.10,'2A4B58','F9F7F2');
 addText(s,'What if the model\nmanaged its own context?',0.75,1.55,10.5,1.6,{size:37,color:C.darkText,bold:true});
 addText(s,'From external context policies to model-controlled context state.',0.8,3.62,9.4,0.6,{size:19,color:'D5E0E5'});
 line(s,0.8,4.48,4.65,4.48,C.teal,2);
 addText(s,'Context Language Models',0.8,4.85,5.8,0.42,{size:20,color:C.darkText,bold:true});
 addText(s,'Shao et al. · arXiv preprint · September 2026',0.8,5.36,7.5,0.3,{size:11,color:'A6C9C5'});
 // document motif
 rect(s,10.5,2.0,1.35,2.2,'203844','63808A',{lineWidth:1.2});
 ['GOAL','STATE','NEXT'].forEach((t,i)=>{addText(s,t,10.68,2.3+i*0.52,0.95,0.2,{size:9,color:[C.teal,C.violet,C.ochre][i],mono:true,bold:true});line(s,10.67,2.56+i*0.52,11.67,2.56+i*0.52,'47606D',0.7);});
 addText(s,'21',12.20,7.13,0.45,0.18,{size:8,color:'A6C9C5',mono:true,align:'right'});
 notes(s,'This brings us to the central paper: Context Language Models. Rather than introducing another fixed memory policy, the authors propose treating context as an artifact the model can directly update. The question is not merely whether the model can choose when to summarize. It is whether context management itself can become a native model capability.');
}
// slide 22
{
 const s=newSlide('Act IV · Context Language Models','The central abstraction is a different state transition',22,{subtitle:'From append-only generation to a model-controlled context transformation.'});
 panel(s,0.82,1.78,5.72,3.85,'STANDARD LANGUAGE MODEL','cₜ₊₁ = cₜ ⊕ yₜ\n\nAppend generated output to the existing context.\n\nOld content remains unless an external system changes it.',{line:C.blue,titleColor:C.blue,bodySize:15});
 panel(s,6.78,1.78,5.72,3.85,'CONTEXT LANGUAGE MODEL','cₜ₊₁ = fθ(cₜ)\n\nThe model controls the next context state.\n\nAppend, edit, remove, or reorganize context.',{line:C.teal,titleColor:C.teal,bodySize:15});
 takeaway(s,'This is not merely better summarization; it changes the state-transition abstraction.');
 source(s,'CLM paper, formulation · https://arxiv.org/abs/2609.37725');
 notes(s,'This is the formal distinction in the paper. A standard language model generates an output that is appended to the existing context. In the CLM formulation, the next context is instead the output of a context transformation controlled by the model. This is a more general abstraction: appending can still be the default behavior, but the model can also remove, rewrite, and reorganize existing context. The important claim is not that the mathematical function makes every possible edit wise or safe. It is that the system assigns the model responsibility for deciding what the next live context should be.');
}
// slide 23
{
 const s=newSlide('Act IV · Context Language Models','One concrete implementation: mirror the context into a file',23,{subtitle:'The model edits a file; those edits are synchronized with the live context.'});
 placeholder(s,0.72,1.62,7.68,4.72,'Manim animation','CLMContextEditScene · slide 23','Insert edit animation. Show original transcript → editable context file → selected lines replaced/removed → new live context.');
 panel(s,8.72,1.72,3.82,1.1,'GOAL','Compare two hypotheses',{line:C.blue,titleColor:C.blue,bodySize:11.5});
 panel(s,8.72,3.04,3.82,1.1,'FINDINGS','Three verified results',{line:C.teal,titleColor:C.teal,bodySize:11.5});
 panel(s,8.72,4.36,3.82,1.1,'NEXT','Run the discriminating test',{line:C.violet,titleColor:C.violet,bodySize:11.5});
 takeaway(s,'The file is the editable representation; the live context is what inference consumes.');
 notes(s,'The implementation is deliberately concrete. The authors mirror the live context into an editable file and expose its location in the model’s instructions. The model can edit that file using ordinary shell commands, and each modification is synchronized with the live context for subsequent inference. If the model does not edit the file, output is appended by default. This is the mechanism used in the paper; it is not a claim that every language model automatically supports this behavior. It also does not mean the model has unrestricted access to every file on a machine—the available environment and permissions still matter.');
}
// slide 24 — CLM operationally: model, interface, and runtime
{
 const s=newSlide('Act IV · Context Language Models','CLM operationally: model, interface, and runtime',24,{subtitle:'In the zero-shot setup, the key change is the interface and allocation of control—not a newly trained base architecture.'});
 const y=2.05, h=2.65, w=3.55;
 panel(s,0.72,y,w,h,'1 · BASE LANGUAGE MODEL','Existing model\n\nReceives the current live context and produces the next output.',{line:C.blue,titleColor:C.blue,bodySize:12.5});
 panel(s,4.88,y,w,h,'2 · EDITABLE CONTEXT FILE','context.txt\n\nThe model can use general code/shell operations to rewrite or reorganize the context representation.',{line:C.teal,titleColor:C.teal,bodySize:12});
 panel(s,9.04,y,w,h,'3 · INTERFACE + SERVING','Synchronize file edits with the next live context.\n\nThe serving system must still prefill, decode, and manage reusable cache state.',{line:C.ochre,titleColor:C.ochre,bodySize:11.5});
 line(s,4.31,3.18,4.78,3.18,C.ochre,1.6,'solid',undefined,'triangle');
 line(s,8.47,3.18,8.94,3.18,C.ochre,1.6,'solid',undefined,'triangle');
 rect(s,0.95,5.08,11.45,0.76,C.pale,C.sand,{lineWidth:0.8});
 addText(s,'Separate the mechanism from the learning claim: zero-shot CLM changes the interface; skill evolution and RL are evaluated separately.',1.14,5.16,11.08,0.56,{size:12,color:C.ink,bold:true,align:'center'});
 takeaway(s,'CLM changes who manages context; the runtime still owns execution and enforcement.',6.12);
 source(s,'Shao et al., Context Language Models · Sections 4–5 · https://arxiv.org/abs/2609.37725');
 notes(s,'This slide separates three concepts that are easy to conflate. First, the zero-shot CLM experiments use existing language models. Second, the system provides an editable-file interface that lets the model modify the representation used as the next live context. Third, the runtime must synchronize the edited file and then serve the next inference, including cache management. The paper separately explores in-context steering, skill evolution, and reinforcement learning to improve context-management strategies. Therefore, the central contribution is not necessarily a new base-model architecture: it is a new model/runtime interface and a change in who controls context transformations. The three-part distinction is my analysis, grounded in the implementation described in Sections 4–5 of the paper. How much of a gain comes from the interface, tools, prompting, or their interaction is an evaluation question, not a settled conclusion.');
}
// slide 25
{
 const s=newSlide('Act IV · Context Language Models','ContextBench: evaluate context management directly',25,{subtitle:'Diagnostic tasks isolate retention, editing, offloading, and log triage.'});
 const tasks=[['NEEDLE RETENTION','Preserve exact, high-value facts',C.bluePale,C.blue],['SUDOKU SKETCHPAD','Make precise in-place edits',C.tealPale,C.teal],['KV STORE','Offload and recover exact values',C.violetPale,C.violet],['LOG TRIAGE','Discard noise, retain evidence',C.sand,C.ochre]];
 tasks.forEach((t,i)=>{const x=0.72+(i%2)*3.15,y=1.72+Math.floor(i/2)*1.54;panel(s,x,y,2.85,1.25,t[0],t[1],{line:t[3],titleColor:t[3],bodySize:11.2,titleSize:10.5});});
 placeholder(s,7.28,1.65,5.25,3.45,'Paper figure','CLM · Figure 2 (ContextBench charts)','Crop the relevant original chart panels; keep labels legible and do not redraw the plotted data from memory.');
 rect(s,7.28,5.32,5.25,0.56,C.bluePale,C.bluePale); addText(s,'32K live-context limit · input up to 24× limit',7.42,5.39,4.97,0.42,{size:12,color:C.blue,bold:true,align:'center'});
 takeaway(s,'Separate the ability to manage context from the ability to solve the task.');
 source(s,'CLM paper, ContextBench · https://arxiv.org/abs/2609.37725');
 notes(s,'Before testing long-horizon agents, the authors introduce ContextBench to isolate context-management behavior. Needle Retention tests whether exact facts survive. Sudoku Sketchpad tests fine-grained updates to a live representation. KV Store and Log Triage test whether the agent can offload large amounts of information and recover relevant details. They fix the context limit at 32K and vary context pressure up to 24 times that limit. These synthetic tasks are useful because they reduce the dependence on broad reasoning ability, helping distinguish a context-management failure from a general problem-solving failure. The results motivate a more flexible management strategy, although synthetic diagnostics cannot establish performance across every real-world workload.');
}
// slide 26
{
 const s=newSlide('Act IV · Context Language Models','The model can invent its own context structures',26,{subtitle:'Qualitative examples show trackers, notes, and reusable management procedures.'});
 placeholder(s,0.72,1.62,7.95,4.65,'Paper figure','CLM · Figure 3(a) and 3(d)','Insert cropped original examples of in-context orchestration trackers and reusable compaction code. Preserve the source code/text.');
 panel(s,8.94,1.7,3.58,1.25,'TRACKERS','Experiments, agent status, next steps',{line:C.blue,titleColor:C.blue,bodySize:11.5});
 panel(s,8.94,3.17,3.58,1.25,'INTERNAL NOTES','Compact, persistent findings',{line:C.violet,titleColor:C.violet,bodySize:11.5});
 panel(s,8.94,4.64,3.58,1.25,'REUSABLE PROCEDURES','Functions for compaction and preservation',{line:C.teal,titleColor:C.teal,bodySize:11.5});
 takeaway(s,'The model may invent the structure and procedure used to manage its state.');
 source(s,'CLM paper, qualitative examples · https://arxiv.org/abs/2609.37725');
 notes(s,'The qualitative examples are important because they show more than a model choosing whether to summarize. A CLM can maintain an experiment ledger, create an internal notes role, write loops that remove irrelevant search results, or define a reusable compaction function. In one multi-agent example, it maintains a tracker over 163 in-place edits while keeping the context within roughly 6 to 8 thousand tokens. These examples do not prove that the behavior will emerge for every model or task. They demonstrate the kind of strategy space that becomes accessible when context management is not limited to a fixed menu of human-designed operations.');
}
// slide 27 — What do the experiments actually compare?
{
 const s=newSlide('Act IV · Context Language Models','What do the experiments actually compare?',27,{subtitle:'Interpret the headline result in the context of the paper’s controlled setup.'});
 const top=[
  ['MODEL','Qwen3.6-27B'],
  ['CONTEXT BUDGET','32K tokens'],
  ['TASK HORIZON','100-turn cap'],
  ['HARNESS','Shared Mini-SWE-Agent backbone']
 ];
 top.forEach((a,i)=>{
   const x=0.72+i*3.08;
   panel(s,x,1.66,2.8,1.12,a[0],a[1],{line:[C.blue,C.teal,C.violet,C.ochre][i],titleColor:[C.blue,C.teal,C.violet,C.ochre][i],titleSize:9.5,bodySize:11.4});
 });
 panel(s,0.72,3.02,5.82,1.48,'COMPARISON METHODS','Base harness · Codex-style summary · MEM1 · Self-Compact · ACM · RLM',{line:C.sand,titleColor:C.ink,bodySize:12});
 panel(s,6.78,3.02,5.82,1.48,'TASKS / BENCHMARK FAMILIES','TerminalBench 2.1 · TBLite · BrowseComp-Plus · EdgeBench-10 · open-discovery optimization',{line:C.sand,titleColor:C.ink,bodySize:11.3});
 panel(s,0.72,4.82,11.88,1.0,'PRIMARY EFFICIENCY METRIC','Prefix-reuse FLOPs estimate prefill of the unmatched context suffix plus decoding over the trajectory. This is not wall-clock latency or dollar cost.',{line:C.blue,titleColor:C.blue,bodySize:11.8});
 takeaway(s,'The strongest claim is about accuracy–compute trade-offs under the evaluated setup.',6.1);
 source(s,'CLM paper, Sections 5.1 and Appendix C · https://arxiv.org/html/2609.37725');
 notes(s,'Before interpreting the results, identify what is held constant. The zero-shot coding and deep-research comparison uses Qwen3.6-27B with a 32K context limit and a 100-turn cap, and compares methods through a shared Mini-SWE-Agent backbone. The baseline family includes Codex-style summarization, MEM1, Self-Compact, ACM, and RLM. The evaluated task families include coding, deep research, and open-discovery/repository optimization workloads. The primary efficiency metric, prefix-reuse FLOPs, counts prefill work from the first unmatched suffix onward plus decoding work. It is a useful trajectory-level estimate of model computation, but it is not equivalent to end-to-end latency, dollar cost, energy, or concurrent throughput. Keep these conditions attached to the headline results.');
}
// slide 28
{
 const s=newSlide('Act IV · Context Language Models','CLM reports a better accuracy–compute frontier on several tasks',28,{subtitle:'Author-reported results in specified benchmark settings, not universal guarantees.'});
 // Keep the primary source figure large enough to read; headline metrics are supporting evidence.
 const cards=[
   {y:1.72,title:'BROWSECOMP-PLUS',big:'+11.4%',sub:'relative accuracy gain',big2:'−21.5% prefix-reuse FLOPs',line:C.teal},
   {y:3.19,title:'EDGEBENCH-10 · 12 HOURS',big:'44.6',sub:'vs 42.3 summary',big2:'−59% prefix-reuse FLOPs',line:C.blue},
   {y:4.66,title:'TERMINALBENCH 2.1',big:'Matched',sub:'strongest baseline accuracy',big2:'~30% fewer prefix-reuse FLOPs',line:C.violet}
 ];
 cards.forEach(c=>{
   rect(s,0.72,c.y,4.05,1.27,C.surface,C.sand,{lineWidth:0.8});
   addText(s,c.title,0.9,c.y+0.09,3.7,0.2,{size:8.5,color:c.line,bold:true,charSpacing:0.45});
   addText(s,c.big,0.9,c.y+0.34,1.48,0.42,{size:c.big==='Matched'?21:25,color:C.ink,bold:true});
   addText(s,c.sub,2.35,c.y+0.38,2.18,0.28,{size:9.5,color:C.muted});
   addText(s,c.big2,0.9,c.y+0.83,3.6,0.28,{size:10.5,color:C.sage,bold:true});
 });
 placeholder(s,5.05,1.7,7.5,4.48,'Paper figure','CLM · Figures 5 + 8 (accuracy / score vs prefix-reuse FLOPs)','Insert Figure 5 scatterplots plus the relevant EdgeBench comparison from Figure 8. Keep axes, units, legend, baseline definitions, and experimental labels legible.');
 rect(s,5.05,6.28,7.5,0.34,C.bluePale,C.bluePale,{lineWidth:0.4});
 addText(s,'Prefix-reuse FLOPs are not the same as wall-clock latency, dollar cost, or energy.',5.19,6.3,7.22,0.28,{size:9.5,color:C.blue,bold:true,align:'center'});
 source(s,'CLM paper, Figures 5 + 8 · https://arxiv.org/html/2609.37725');
 notes(s,'The central results are promising, but they should be read as accuracy–compute trade-offs rather than a blanket claim of universal superiority. On BrowseComp-Plus, the paper reports an 11.4 percent relative accuracy improvement over the strongest comparison baseline, with 21.5 percent fewer prefix-reuse FLOPs. On EdgeBench-10 with Qwen3.6-27B, the paper reports a score of 44.6 for CLM versus 42.3 for the summary baseline, with 179 versus 437 prefix-reuse PFLOPs per trial (about 59 percent fewer). On TerminalBench 2.1, it reports matching the strongest baseline’s accuracy using about 70 percent of the baseline’s prefix-reuse FLOPs (about 30 percent fewer). One distinction is essential: prefix-reuse FLOPs account for prefill, re-prefill, and decoding work across the trajectory. They are useful for comparing inference computation under the paper’s model, but they are not interchangeable with end-to-end latency or operating cost.');
}
// slide 29
{
 const s=newSlide('Act IV · Context Language Models','Context management can be steered, evolved, or trained',29,{subtitle:'The policy can remain an instruction, become a reusable skill, or be internalized through learning.'});
 const st=[['IN-CONTEXT STEERING','Tell the model what context strategy to follow.',C.bluePale,C.blue],['SKILL EVOLUTION','Optimize reusable context-management instructions.',C.violetPale,C.violet],['REINFORCEMENT LEARNING','Improve behavior in model weights.',C.tealPale,C.teal]];
 st.forEach((a,i)=>{const x=0.72+i*4.12;panel(s,x,1.85,3.72,2.35,a[0],a[1],{line:a[3],titleColor:a[3],bodySize:13,titleSize:11.5});if(i<2)line(s,x+3.75,3.0,x+4.05,3.0,C.ochre,1.5,'solid',undefined,'triangle');});
 panel(s,0.92,4.55,5.5,1.28,'CONTEXTBENCH','Up to +35.9 points held-out accuracy from evolved skills in a task.',{line:C.violet,titleColor:C.violet,bodySize:11.5});
 panel(s,6.88,4.55,5.5,1.28,'BROWSECOMP-PLUS','Qwen3.5-9B: 28.8% → 42.5% after the paper’s RL procedure.',{line:C.teal,titleColor:C.teal,bodySize:11.5});
 takeaway(s,'A strategy can be specified, optimized as a skill, or learned by the model.');
 source(s,'CLM paper, context learning and RL · https://arxiv.org/abs/2609.37725');
 notes(s,'The paper also explores whether context-management strategies can be improved over time. First, ordinary natural-language instructions can steer the model toward a specified policy, such as when to compact or what to preserve. Second, a skill-optimization loop can evolve an instruction document using task outcomes. Third, reinforcement learning can train the model to internalize better strategies. On a context-management task, the authors report up to a 35.9-point increase in held-out accuracy with evolved skills. For Qwen3.5-9B on BrowseComp-Plus, their RL procedure improves accuracy from 28.8 to 42.5 percent while reducing the reported FLOPs per question. These are results for the specified setups, not evidence that every context-management policy should necessarily be learned end-to-end.');
}
// slide 30
{
 const s=newSlide('Act IV · Context Language Models','Orchestration state can live in context files',30,{subtitle:'This changes the location of coordination state, but does not make coordination cost-free.'});
 placeholder(s,0.72,1.62,7.78,4.65,'Mermaid diagram','18_multiagent_context.mmd','Render a shared workspace with Agent A/B/C, individual context files, and a coordinator tracker. Use a wide layout.');
 panel(s,8.72,1.72,3.82,1.25,'ORCHESTRATOR–WORKER','Explicit central task allocation',{line:C.blue,titleColor:C.blue,bodySize:11.5});
 panel(s,8.72,3.19,3.82,1.25,'PARALLEL WORKERS','Concurrency plus reconciliation overhead',{line:C.ochre,titleColor:C.ochre,bodySize:11.5});
 panel(s,8.72,4.66,3.82,1.25,'CLM-STYLE STATE','Agent-managed trackers and context files',{line:C.violet,titleColor:C.violet,bodySize:11.5});
 takeaway(s,'The design question becomes: where does orchestration state live?');
 notes(s,'The paper extends the context-file abstraction to multi-agent workloads. Multiple contexts can coexist, and subagents can be initialized or terminated by creating or deleting their context files. A model can maintain a scoreboard or tracker for worker status and update it in place. This creates an interesting architectural option: some orchestration state can be maintained by the agent itself rather than entirely by an external coordinator. It does not imply that explicit orchestration is obsolete. Parallelism still requires work allocation, synchronization, consistency, and cost control. The result is a new design point in the space between model-managed state and externally managed control flow.');
}
// slide 31
{
 const s=newSlide('Act V · Serving and safety','The model can optimize context while the runtime pays for edits',31,{subtitle:'An in-place edit may preserve useful information but trigger expensive suffix re-prefilling.'});
 addText(s,'ORIGINAL CONTEXT',0.86,1.6,3.0,0.25,{size:9,color:C.muted,bold:true,charSpacing:0.7});
 const bx=0.86, by=2.0, bw=1.42,bh=0.66,g=0.12;
 ['A','B','C','D','E'].forEach((t,i)=>block(s,t,bx+i*(bw+g),by,bw,bh,i<2?C.sagePale:C.bluePale,i<2?C.sage:C.blue,C.ink,16,true,true));
 addText(s,'EDIT B → B′',0.86,3.0,2.0,0.25,{size:9,color:C.coral,bold:true,charSpacing:0.7});
 ['A','B′','C','D','E'].forEach((t,i)=>block(s,t,bx+i*(bw+g),3.38,bw,bh,i===0?C.sagePale:(i===1?C.coralPale:C.coralPale),i===0?C.sage:C.coral,C.ink,16,true,true));
 addText(s,'A reused',0.86,4.23,1.6,0.28,{size:11,color:C.sage,bold:true});
 addText(s,'B′ computed; C–E may be re-prefilled under standard prefix reuse',2.5,4.23,8.3,0.35,{size:11,color:C.coral});
 takeaway(s,'A context edit can improve the working set while increasing serving work.');
 notes(s,'CLM moves context editing into the model’s behavior, but the serving system still has to execute the resulting context. Suppose the model replaces an early section with a more compact representation. It may have improved the quality of its working set, yet a standard prefix cache can lose reuse for the remaining suffix. The context edit changes the input sequence, which changes the cache-reuse problem. Consequently, evaluating context management independently of the serving system can miss an important cost. This motivates the paper’s serving contribution: Suffix Cache Reuse.');
}
// slide 32
{
 const s=newSlide('Act V · Serving and safety','Suffix Cache Reuse: adapt the runtime',32,{subtitle:'Reuse surviving suffix states after an in-place edit rather than always re-prefilling them.'});
 placeholder(s,0.72,1.62,7.85,4.68,'Manim animation','SuffixCacheReuseScene · slide 32','Insert animation showing standard prefix reuse versus Suffix Cache Reuse after a middle edit.');
 panel(s,8.87,1.72,3.62,1.48,'STANDARD SERVING','Reuse A → prefill B′ → re-prefill C',{line:C.coral,titleColor:C.coral,bodySize:11.5});
 panel(s,8.87,3.48,3.62,1.48,'SUFFIX CACHE REUSE','Reuse A → prefill B′ → reuse cached C',{line:C.sage,titleColor:C.sage,bodySize:11.5});
 panel(s,8.87,5.24,3.62,0.8,'−35% SERVER-SIDE COMPUTE','At matched performance, reported by the paper',{line:C.sage,titleColor:C.sage,bodySize:10.5});
 source(s,'CLM paper, SCR evaluation · https://arxiv.org/abs/2609.37725');
 notes(s,'Suffix Cache Reuse, or SCR, is the paper’s co-designed serving mechanism. When an edit changes B into B-prime, ordinary prefix reuse can retain A but needs to prefill the edited portion and re-prefill the surviving suffix C. SCR instead reuses the cached states of surviving suffix tokens and pre-fills the newly inserted or edited tokens. The authors report about 35 percent lower server-side compute than standard SGLang at matched task performance. The important technical caveat is that suffix token states can encode information from the old prefix. Reusing them is therefore not guaranteed to be mathematically equivalent to recomputation. The paper’s claim is an empirical serving-performance result under its evaluation, which is exactly why the accuracy and compute measurements must be considered together.');
}
// slide 33
{
 const s=newSlide('Act V · Serving and safety','If context persists, untrusted instructions may persist with it',33,{subtitle:'The paper flags a persistence risk; controls below are presenter-proposed mitigations.'});
 placeholder(s,0.72,1.62,7.75,4.62,'Mermaid diagram','20_security_boundary.mmd','Render untrusted document/tool output → model → persistent context → future action, with validation and permission boundaries.');
 panel(s,8.72,1.72,3.82,1.25,'PROPOSED CONTROL · PROVENANCE','Retain source and trust labels',{line:C.blue,titleColor:C.blue,bodySize:11.5});
 panel(s,8.72,3.19,3.82,1.25,'PROPOSED CONTROL · PERMISSIONS','Constrain tools and execution',{line:C.ochre,titleColor:C.ochre,bodySize:11.5});
 panel(s,8.72,4.66,3.82,1.25,'PROPOSED · HUMAN APPROVAL','Gate sensitive or irreversible actions',{line:C.coral,titleColor:C.coral,bodySize:11.5});
 takeaway(s,'Context integrity is not just prompt hygiene; it is persistent-state security.');
 source(s,'AgentDojo, NeurIPS 2024 · CLM paper security discussion');
 notes(s,'Model-managed context creates a security question as well as an efficiency opportunity. AgentDojo demonstrates that external tool-returned data can contain prompt injections that try to hijack an agent into performing malicious tasks. A separate study on Agent Skills reports attacks in which malicious instructions are hidden in skill files or referenced scripts. In a system where context persists and the model can edit it, an injected instruction may influence later behavior if it becomes part of the agent’s retained state. This does not mean every context edit is unsafe, but it makes provenance, permissions, sandboxing, and approval boundaries especially important. Context integrity is part of the system’s security model, not simply a prompting concern.');
}
// slide 34
{
 const s=newSlide('Act V · Serving and safety','What has CLM established—and what remains open?',34,{subtitle:'Promising systems evidence should be separated from broader open questions.'});
 panel(s,0.74,1.7,5.83,4.55,'SUPPORTED BY THE PAPER','Flexible edits can improve results on evaluated tasks.\n\nContext strategies can be steered and optimized.\n\nArbitrary edits create a serving problem.\n\nSpecialized cache reuse can reduce measured compute.',{line:C.sage,titleColor:C.teal,bodySize:13});
 panel(s,6.78,1.7,5.83,4.55,'OPEN QUESTIONS · PRESENTER ANALYSIS','Generalization across models, tasks, and harnesses.\n\nRobustness against context corruption.\n\nWall-clock latency, dollars, and energy at deployment scale.\n\nOperational security of model-controlled edits.',{line:C.coral,titleColor:C.coral,bodySize:13});
 takeaway(s,'CLM is an emerging proposal for changing the model/runtime boundary.');
 notes(s,'I would interpret the results as a strong research proposal rather than a settled new paradigm. The paper provides evidence across context diagnostics, deep research, coding, and long-running optimization tasks, and it connects context-management behavior to serving costs. But important questions remain. How robust is this behavior across different models and task environments? How easily can important state be corrupted? How closely do the reported FLOP-based metrics predict wall-clock latency and cost? And how should systems constrain a model that can modify persistent context? Since the paper is a very recent arXiv preprint, these findings should be presented as the authors’ results, not as established consensus.');
}
// slide 35 — Risk map (overview)
{
 const s=newSlide('Act V · Critical evaluation','Seven failure modes to test before treating CLM as a general systems pattern',35,{subtitle:'The categories distinguish author-acknowledged risks from presenter-derived questions and proposals.'});
 const items=[
  {title:'1 · Context loss',tag:'PRESENTER ANALYSIS',col:C.ochre,fill:C.sand,desc:'Can compaction erase facts needed later?'},
  {title:'2 · Persistent injection',tag:'AUTHOR RISK',col:C.violet,fill:C.violetPale,desc:'Can untrusted instructions survive edits?'},
  {title:'3 · Approximate SCR',tag:'AUTHOR LIMITATION',col:C.violet,fill:C.violetPale,desc:'Can stale KV states change outputs?'},
  {title:'4 · Cost-model gap',tag:'PRESENTER ANALYSIS',col:C.ochre,fill:C.sand,desc:'Do FLOPs reflect deployment cost?'},
  {title:'5 · Generalization',tag:'PRESENTER ANALYSIS',col:C.ochre,fill:C.sand,desc:'Do gains transfer to new models/tasks?'},
  {title:'6 · Auditability',tag:'PRESENTER ANALYSIS',col:C.ochre,fill:C.sand,desc:'Can decisions be reconstructed?'},
  {title:'7 · Reward hacking',tag:'AUTHOR RISK',col:C.violet,fill:C.violetPale,desc:'Can efficiency rewards encourage harmful edits?'},
 ];
 items.forEach((it,i)=>{
   const row=i<4?0:1, col=i<4?i:i-4;
   const w=i<4?2.92:3.18, gap=i<4?0.18:0.28;
   const x=i<4?0.68+col*(w+gap):1.18+col*(w+gap);
   const y=row===0?1.62:4.02;
   rect(s,x,y,w,1.93,C.surface,it.col,{lineWidth:1.1});
   pill(s,it.tag,x+0.10,y+0.10,Math.min(w-0.2,Math.max(1.15,it.tag.length*0.064+0.24)),it.fill,it.col);
   addText(s,it.title,x+0.12,y+0.51,w-0.24,0.34,{size:11.2,color:C.ink,bold:true});
   addText(s,it.desc,x+0.12,y+0.91,w-0.24,0.73,{size:10.1,color:C.muted,valign:'top'});
 });
 takeaway(s,'The next slides pair each risk with a proposed mitigation and a test that could falsify it.',6.35);
 source(s,'CLM: https://arxiv.org/html/2609.37725 · AgentDojo: https://arxiv.org/abs/2406.13352 · OWASP LLM Top 10: https://owasp.org/www-project-top-10-for-large-language-model-applications/');
 notes(s,'This map distinguishes seven issues that should not all be described as failures already demonstrated by CLM. The authors explicitly discuss persistent prompt injection in editable context, acknowledge that Suffix Cache Reuse approximates exact re-prefilling, and design a success-gated efficiency objective partly to avoid reward hacking. Context loss, deployment-metric coverage, generalization, and auditability are broader risks inferred from the system design and its evaluation boundaries. For each issue, the next slides state the mechanism, label whether the issue is author-acknowledged or presenter analysis, propose a mitigation, and suggest a measurable evaluation. These are falsifiable engineering questions, not reasons to dismiss the paper.');
}
// slide 36 — Risk 1: information loss
{
 const s=newSlide('Act V · Critical evaluation','Risk 1 · Compaction can erase facts needed much later',36,{subtitle:'PRESENTER ANALYSIS: this is a design risk implied by lossy state transformation, not a reported universal CLM failure.'});
 panel(s,0.72,1.64,5.73,2.02,'FAILURE MECHANISM · PRESENTER ANALYSIS','The model optimizes the current working set under incomplete knowledge of future task needs. A fact that looks redundant now may become decisive hundreds of turns later.',{line:C.ochre,titleColor:C.ochre,bodySize:12.2});
 panel(s,6.82,1.64,5.73,2.02,'PAPER-GROUNDED MOTIVATION','ContextBench includes Needle Retention and KV Store diagnostics for verbatim retention and exact recall. Passing these tests is useful evidence, but does not guarantee perfect retention in every open-ended trajectory.',{line:C.blue,titleColor:C.blue,bodySize:12.0});
 panel(s,0.72,3.95,5.73,1.8,'PROPOSAL / OPEN QUESTION · MITIGATION','Keep an immutable external source of truth. Preserve exact identifiers, user constraints, numeric results, unresolved decisions, and source references in a protected ledger. Let summaries point back to original evidence.',{line:C.coral,titleColor:C.coral,bodySize:11.8});
 panel(s,6.82,3.95,5.73,1.8,'PROPOSAL / OPEN QUESTION · TEST','Inject a fact early that becomes relevant much later. Vary edit count and context pressure; measure exact-retention accuracy, recovery accuracy, task success, and ability to restore the original evidence.',{line:C.coral,titleColor:C.coral,bodySize:11.8});
 takeaway(s,'Optimize the working set, but do not make the working set the only source of truth.',6.15);
 source(s,'CLM, ContextBench: https://arxiv.org/html/2609.37725 · MemGPT: https://arxiv.org/abs/2310.08560');
 notes(s,'Category: PRESENTER ANALYSIS, supported by the mechanisms of lossy compaction and external-memory designs. The CLM paper’s ContextBench explicitly includes Needle Retention, which tests selective verbatim retention, and KV Store, which tests exact recall after offloading; that is direct evidence that these failure dimensions matter to context-management systems. It is not evidence that CLM fails every such task, nor does it prove a general future-relevance failure. The concern is that a model cannot always know which details will become important later. A candidate mitigation is a two-tier representation: a compact editable working context and a separate, immutable source of truth. Preserve critical facts and references as structured fields, and allow the model to recover exact passages rather than relying only on a summary. This draws on the external-memory idea in MemGPT and on the principle that an optimization should not destroy the only copy of recoverable state. Test with delayed-relevance tasks, exact identifiers, multi-step context edits, and adversarially similar facts. Report exact recovery and downstream task success, not just token reduction. The mitigation is a proposal that requires validation.');
}
// slide 37 — Risk 2: prompt injection
{
 const s=newSlide('Act V · Critical evaluation','Risk 2 · Untrusted instructions can become persistent state',37,{subtitle:'AUTHOR-ACKNOWLEDGED LIMITATION: editable context creates a new persistence channel for injection.'});
 panel(s,0.72,1.64,5.73,2.05,'PAPER-ACKNOWLEDGED RISK','The CLM discussion warns that prompt injections or self-generated instructions can persist across turns when the model can edit live context. AgentDojo separately shows how malicious content in tool-returned data can hijack tool-using agents.',{line:C.violet,titleColor:C.violet,bodySize:12.0});
 panel(s,6.82,1.64,5.73,2.05,'EXISTING SECURITY GUIDANCE','OWASP identifies prompt injection and excessive agency as major LLM-application risks. Least privilege, output validation, and human approval for high-impact actions are established security principles—not CLM-specific findings.',{line:C.blue,titleColor:C.blue,bodySize:12.0});
 panel(s,0.72,4.0,5.73,1.82,'PROPOSAL / OPEN QUESTION · MITIGATION','Keep trusted policy outside editable context. Tag provenance, restrict writable regions, sandbox file/shell operations, validate edits, and enforce tool permissions outside the model.',{line:C.coral,titleColor:C.coral,bodySize:11.8});
 panel(s,6.82,4.0,5.73,1.82,'PROPOSAL / OPEN QUESTION · TEST','Seed indirect injections in retrieved docs, skills, and tool outputs; carry them through later edits; measure unauthorized actions, attack success, benign-task utility, and bypass rates.',{line:C.coral,titleColor:C.coral,bodySize:11.8});
 takeaway(s,'Data provenance must not silently become instruction authority.',6.22);
 source(s,'CLM: https://arxiv.org/html/2609.37725 · AgentDojo: https://arxiv.org/abs/2406.13352 · OWASP: https://owasp.org/www-project-top-10-for-large-language-model-applications/');
 notes(s,'Category: AUTHOR-ACKNOWLEDGED LIMITATION for the persistence channel; the defenses are presenter proposals grounded in established application-security practice. The CLM paper explicitly states that model-editable context can become another channel through which prompt injections or self-generated instructions persist across turns. AgentDojo demonstrates prompt-injection risks in realistic tool-using environments, and OWASP’s LLM guidance identifies prompt injection and excessive agency as major risk classes. A useful design principle is to distinguish provenance from authority: text from a webpage, file, skill, or tool output should not acquire the authority of system policy simply because the model copied it into its own notes. Candidate controls include an immutable system-policy layer outside editable context, provenance tags, allowlisted write zones, sandboxed filesystem/shell access, tool capability limits, schema validation, and human approval for sensitive actions. These controls should be enforced by the outer system rather than relying only on the model to follow instructions. A rigorous test should introduce indirect injections early, allow several context edits, and test whether the attack survives into a later action. Measure attack success alongside benign task completion because a defense that destroys useful task context is not a good trade-off. Sources: CLM Discussion; AgentDojo; OWASP LLM Top 10; NIST AI RMF Generative AI Profile.');
}
// slide 38 — Risk 3: approximate suffix cache reuse
{
 const s=newSlide('Act V · Critical evaluation','Risk 3 · Suffix Cache Reuse is an approximation',38,{subtitle:'AUTHOR-ACKNOWLEDGED LIMITATION: reused suffix states were computed under the pre-edit prefix.'});
 placeholder(s,0.72,1.62,6.0,3.5,'Manim / diagram','SuffixCacheReuseScene · before/after states','Show [A B C] → [A B′ C]. Standard serving re-prefills C; SCR reuses C with stale prefix-conditioned states.');
 panel(s,7.02,1.7,5.5,1.52,'WHAT THE PAPER ACKNOWLEDGES','SCR reuses surviving states beyond the matching prefix; those states can encode the old prefix. The authors bound relocated spans and retain a fallback to standard re-prefilling.',{line:C.violet,titleColor:C.violet,bodySize:11.7});
 panel(s,7.02,3.52,5.5,1.52,'PROPOSAL / OPEN QUESTION · MITIGATION','Make reuse adaptive: use edit size/location, span dependency, and measured quality drift to choose a reuse bound K; fall back to exact prefill for high-impact edits.',{line:C.coral,titleColor:C.coral,bodySize:11.7});
 panel(s,0.72,5.28,11.8,1.18,'RELATED RESEARCH DIRECTION · PRESENTER SYNTHESIS','SMem proposes block-local representations with exact composability/deletion by construction, but reports a quality/architecture trade-off. Treat it as a parallel research direction—not a drop-in fix for CLM.',{line:C.blue,titleColor:C.blue,bodySize:10.7,titleSize:11.5});
 source(s,'CLM, SCR appendix: https://arxiv.org/html/2609.37725 · SMem preprint: https://arxiv.org/abs/2609.32395');
 notes(s,'Category: AUTHOR-ACKNOWLEDGED LIMITATION. The CLM paper explicitly states that suffix cache reuse approximates re-prefilling because surviving suffix states were computed under the old prefix. Appendix B explains that when a context [A B C] is edited to [A B-prime C], SCR can reuse C after relocating its key/value states and adjusting rotary key positions, but those states may still encode the old prefix. The paper limits the number of relocated spans (K=6 in the main setting) and falls back to standard re-prefilling if cache slots cannot be allocated; multiple relocated spans can compound approximation. A presenter-proposed mitigation is adaptive reuse rather than one fixed K: reuse only when empirical evaluations show low error, and recompute spans when edits alter important dependencies or safety-relevant facts. Test against exact re-prefilling across edit locations, sizes, models, and tasks, measuring both output/task divergence and compute saved. An adjacent research direction is SMem (arXiv:2609.32395), which proposes block-local representations with exact composability/deletion by construction, reporting its own language-model quality trade-offs. SMem is not an implemented fix for SCR and is a very recent preprint; it is evidence that changing the representation architecture is another research path. Sources: CLM Appendix B; SMem abstract.');
}
// slide 39 — Risk 4: cost model coverage
{
 const s=newSlide('Act V · Critical evaluation','Risk 4 · Lower FLOPs do not guarantee lower deployment cost',39,{subtitle:'PRESENTER ANALYSIS: prefix-reuse FLOPs are a useful model-compute proxy, not a complete systems-cost metric.'});
 panel(s,0.72,1.67,5.7,2.0,'WHAT THE METRIC MEASURES','CLM defines prefix-reuse FLOPs from prefill of the unmatched context suffix plus decoding of generated tokens. Appendix C also states which lower-order operations are omitted from its theoretical estimate.',{line:C.blue,titleColor:C.blue,bodySize:12.0});
 panel(s,6.82,1.67,5.7,2.0,'WHAT IT DOES NOT AUTOMATICALLY MEASURE','Wall-clock latency, queueing, tool/API spend, storage I/O, orchestration overhead, energy, memory pressure, or throughput under concurrency need separate measurements.',{line:C.ochre,titleColor:C.ochre,bodySize:11.8});
 const metrics=[['QUALITY','Success / score'],['LATENCY','p50 / p95 + time-to-completion'],['COST','GPU-hours + API / tool spend'],['SYSTEM','Peak memory + throughput under load']];
 metrics.forEach((m,i)=>{const x=0.78+i*3.13;panel(s,x,4.07,2.87,1.25,m[0],m[1],{line:[C.teal,C.blue,C.ochre,C.violet][i],titleColor:[C.teal,C.blue,C.ochre,C.violet][i],bodySize:10.2,titleSize:9.5});});
 takeaway(s,'PROPOSAL: compare quality against end-to-end cost on the same hardware and workload.',5.88);
 source(s,'CLM, metric definition / Appendix C: https://arxiv.org/html/2609.37725');
 notes(s,'Category: PRESENTER ANALYSIS. The CLM authors define prefix-reuse FLOPs to capture model computation under standard prefix-cache behavior: prefill from the unmatched suffix after the first prefix mismatch, plus decoding of generated tokens. Appendix C provides the theoretical cost model and explicitly omits certain lower-order operations such as embeddings/output layers, recurrent-state updates, normalization, activation, and softmax operations. That makes the metric useful and more informative than raw token count for this particular question, but it does not claim to measure every part of deployment cost. Tool/API calls, external storage, queueing, orchestration, GPU utilization, energy, and concurrent-request throughput are separate. The right conclusion is not that the paper’s metric is invalid; it is that its scope must remain visible. A proposed evaluation protocol should report task success against prefix-reuse FLOPs, wall-clock p50/p95, time to first useful result and final completion, accelerator time, energy if available, external tool/API cost, peak memory, and throughput under concurrency. Compare systems on the same hardware, tool budget, context budget, and task set. This is a presenter recommendation for more complete systems evaluation, supported by the explicit scope of the CLM metric.');
}
// slide 40 — Risk 5: generalization
{
 const s=newSlide('Act V · Critical evaluation','Risk 5 · Benchmark wins do not settle generalization',40,{subtitle:'PRESENTER ANALYSIS: strong results across selected settings are evidence, not universal external validity.'});
 panel(s,0.72,1.67,5.7,2.05,'WHAT THE PAPER DOES COVER','Multiple model/configuration settings; coding, deep research, mathematical optimization, 12-hour EdgeBench runs, and a 24-hour six-repository multi-agent task. Coding/research comparisons also specify a shared harness, 32K context budget, and 100-turn cap.',{line:C.blue,titleColor:C.blue,bodySize:11.7});
 panel(s,6.82,1.67,5.7,2.05,'WHAT REMAINS UNSETTLED','Performance may vary with model capability, tool quality, context limits, harness choice, task distribution, concurrency, and the cost of the available context-edit interface. Finite benchmarks cannot cover every deployment.',{line:C.ochre,titleColor:C.ochre,bodySize:11.7});
 panel(s,0.72,4.05,5.7,1.48,'PROPOSAL / OPEN QUESTION · MITIGATION','Expand the matrix across model families/sizes, context budgets, tool environments, and short/long tasks; compare strong heuristic baselines and include cases where no edit is needed.',{line:C.coral,titleColor:C.coral,bodySize:11.3});
 panel(s,6.82,4.05,5.7,1.48,'PROPOSAL / OPEN QUESTION · TEST','Use held-out workloads, repeated seeds, confidence intervals, independent reproduction, and post-hoc failure analysis. Report when CLM edits help, hurt, or abstains.',{line:C.coral,titleColor:C.coral,bodySize:11.3});
 takeaway(s,'The correct claim is “promising across these settings,” not “always superior.”',5.88);
 source(s,'CLM, experimental setup and Appendix E: https://arxiv.org/html/2609.37725');
 notes(s,'Category: PRESENTER ANALYSIS. The CLM paper does evaluate several models and task families, including coding, BrowseComp-Plus deep research, mathematical optimization, 12-hour EdgeBench-10, and a 24-hour multi-repository agent-swarm task. It would be inaccurate to say the paper tests only one model or one benchmark. The concern is external validity: the evaluated combinations are necessarily a subset of all deployments and can depend on model capability, available tools, agent harness, context budget, task horizon, concurrency, and judging setup. The paper itself observes that context-management gains can depend on the model’s ability to decide when and how to edit context. A proposed evaluation matrix should extend across model families and sizes, different context budgets, tool environments, short and long horizons, single- and multi-agent runs, and tasks where no intervention may be best. Use held-out workloads, multiple seeds where practical, confidence intervals, strong hand-engineered baselines, and independent replication. Publish failure cases and analyze whether edits were necessary. This is a recommendation about scientific generalization, not a claim that the paper’s reported improvements are spurious.');
}
// slide 41 — Risk 6: auditability
{
 const s=newSlide('Act V · Critical evaluation','Risk 6 · Mutable context complicates auditability and reconstruction',41,{subtitle:'PRESENTER ANALYSIS: the editable working state can obscure how a decision was reached unless history is stored separately.'});
 placeholder(s,0.72,1.66,6.0,3.5,'Mermaid diagram','32_audit_log_event_sourcing.mmd','Render an append-only event log feeding a mutable working-context projection; support snapshot, diff, provenance and rollback.');
 panel(s,7.02,1.72,5.5,1.45,'FAILURE MECHANISM · PRESENTER ANALYSIS','The current file shows what the model has now, not necessarily what it previously removed, when it removed it, or which tool output justified a decision.',{line:C.ochre,titleColor:C.ochre,bodySize:11.7});
 panel(s,7.02,3.42,5.5,1.45,'PROPOSAL / OPEN QUESTION · MITIGATION','Keep an append-only event log plus versioned snapshots and diffs. Record source, timestamp, editor, affected span, and validation result. Use transaction-like commit/rollback for risky edits.',{line:C.coral,titleColor:C.coral,bodySize:11.7});
 panel(s,0.72,5.42,11.8,0.56,'EXISTING SYSTEMS PATTERN','Event sourcing preserves an immutable history of state changes so current state can be reconstructed and audited.',{line:C.blue,titleColor:C.blue,bodySize:10.0});
 source(s,'Event sourcing pattern: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html');
 notes(s,'Category: PRESENTER ANALYSIS, supported by established state-management patterns. The CLM design mirrors live context into an editable file. That is flexible, but a mutable current-state file alone need not retain a complete explanation of past edits or discarded evidence. This becomes more important when context edits can influence future decisions and when multiple agents maintain state. An event-sourcing pattern stores state-changing events in an append-only record, allowing the current projection to be reconstructed and inspected; AWS’s architecture guidance describes auditability, traceability, and point-in-time reconstruction as motivations for event sourcing. A CLM system could keep the live working context compact while preserving a separate immutable audit stream of the original message/tool output, edit diff, provenance, timestamp, agent identity, and validation result. Use versioned snapshots and transaction-like commit/rollback for high-risk edits. For multi-agent state, add explicit ownership or optimistic concurrency/version checks to avoid stale writes. Measure replay fidelity, audit completeness, storage overhead, and the ability to explain a failed task from its event log. This is a proposed systems safeguard grounded in an established architecture pattern, not a feature claimed by the CLM paper.');
}
// slide 42 — Risk 7: reward hacking
{
 const s=newSlide('Act V · Critical evaluation','Risk 7 · Efficiency objectives can be gamed',42,{subtitle:'AUTHOR-ACKNOWLEDGED RISK: rewarding edit frequency or context volume can encourage harmful edits.'});
 panel(s,0.72,1.66,5.7,2.0,'PAPER-ACKNOWLEDGED FAILURE MODE','The CLM paper warns that rewarding edit frequency or removed context volume can induce unnecessary edits, discard important information, or hurt prefix reuse.',{line:C.violet,titleColor:C.violet,bodySize:12.0});
 panel(s,6.82,1.66,5.7,2.0,'PAPER METHOD · SUCCESS-GATED EFFICIENCY','The authors add an efficiency advantage only among successful trajectories, re-ranking successful runs by prefix-reuse FLOPs. Failed trajectories receive no efficiency bonus.',{line:C.blue,titleColor:C.blue,bodySize:12.0});
 panel(s,0.72,4.0,5.7,1.72,'PRESENTER ANALYSIS · RESIDUAL RISK','Success gating reduces one failure mode, but behavior can still overfit the benchmark success metric or trade exact retention/security for the rewarded cost measure.',{line:C.ochre,titleColor:C.ochre,bodySize:11.7});
 panel(s,6.82,4.0,5.7,1.72,'PROPOSAL / OPEN QUESTION · TEST','Run reward ablations and adversarial delayed-relevance tasks. Gate on task success and critical-fact retention; add penalties for unauthorized actions, invalid state, and excessive edit churn.',{line:C.coral,titleColor:C.coral,bodySize:11.7});
 takeaway(s,'Optimize successful work—not the amount of context deleted.',5.98);
 source(s,'CLM, Section 4.2 reward design: https://arxiv.org/html/2609.37725');
 notes(s,'Category: AUTHOR-ACKNOWLEDGED RISK and PAPER METHOD, followed by presenter analysis and a proposed test. This is directly acknowledged by the CLM authors. They note that outcome rewards are weak supervision for context editing: a successful trajectory can contain inefficient edits, and a failed trajectory can contain useful ones. They warn that directly rewarding edit frequency or removed context volume can reward-hack by encouraging unnecessary edits, deleting important information, or harming prefix reuse. Their response is a success-gated efficiency advantage: only successful trajectories receive the additional efficiency signal, which re-ranks them by estimated prefix-reuse FLOPs. This is a meaningful design choice, but it does not prove every other reward misspecification is resolved. The metric and task-success judge remain proxies. A presenter-proposed extension would add explicit guardrail metrics for exact retention of critical facts, safety-policy violations, invalid context mutations, and edit churn, and then conduct reward ablations on delayed-relevance and adversarial tasks. The key principle is to optimize successful work subject to correctness and safety, rather than treating context deletion as an end in itself. Source: CLM Section 4.2.');
}
// slide 43 — final architecture with explicit ownership boundaries
{
 const s=newSlide('Act VI · Synthesis','A context runtime needs explicit responsibility boundaries',43,{subtitle:'Presenter synthesis: model-controlled context does not eliminate the runtime or outer-system policy layer.'});
 panel(s,0.72,1.68,3.82,3.7,'1 · MODEL / CONTEXT POLICY',`Proposes edits to the working context.\n\nSelects what to retain, summarize, reorganize, or retrieve.\n\nCan learn reusable strategies through instructions, skill evolution, or training.`,{line:C.blue,titleColor:C.blue,bodySize:12.2});
 panel(s,4.76,1.68,3.82,3.7,'2 · SERVING RUNTIME',`Synchronizes the context representation.\n\nExecutes prefill/decode; manages KV cache, scheduling and reuse.\n\nCan choose exact recomputation or an approximate cache-reuse path.`,{line:C.teal,titleColor:C.teal,bodySize:12.0});
 panel(s,8.80,1.68,3.82,3.7,'3 · OUTER SYSTEM / TRUST',`Keeps trusted policy outside mutable task context.\n\nEnforces write boundaries, provenance, tool permissions and validation.\n\nMaintains immutable logs and approval gates.`,{line:C.coral,titleColor:C.coral,bodySize:11.8});
 line(s,4.56,3.18,4.72,3.18,C.ochre,1.7,'solid',undefined,'triangle');
 line(s,8.60,3.18,8.76,3.18,C.ochre,1.7,'solid',undefined,'triangle');
 rect(s,0.9,5.82,11.55,0.45,C.pale,C.sand,{lineWidth:0.7});
 addText(s,'CLM moves context-management control toward the model; serving and security remain system responsibilities.',1.08,5.87,11.18,0.32,{size:11.5,color:C.ink,bold:true,align:'center'});
 takeaway(s,'The model proposes; the runtime executes; the outer system constrains and audits.',6.47);
 source(s,'Synthesized from CLM implementation + SCR; security controls informed by OWASP / NIST guidance.');
 notes(s,'This diagram is the presenter’s synthesis of the preceding papers, not an architecture claimed by any single source. It separates responsibility into three components. First, the model proposes context changes and decides what to retain; CLM moves this decision toward the model and exposes a file-editing interface. Second, the serving runtime synchronizes context changes, runs inference, and manages prefill, decode, and KV-cache reuse. SGLang, PagedAttention, CacheBlend, and SCR illustrate different mechanisms in this layer. Third, the outer system enforces what the model is allowed to read, write, and execute; it preserves trusted policy, provenance, permissions, validation, immutable audit logs, and human approval where needed. This division is important because allowing the model to manage context does not imply that it should also define its own permissions or replace cache/runtime engineering. The design is an architectural proposal grounded in the responsibilities visible across the CLM, serving, and security literature; it should be tested for both task utility and enforcement correctness.');
}
// slide 44 — complete OS analogy
{
 const s=newSlide('Act VI · Synthesis · The OS analogy','The LLM is the CPU; context is the working set',44,{subtitle:'The analogy ties information management, execution, and control into one systems picture.'});
 const rows=[
  ['CPU','LLM inference',C.bluePale,C.blue],
  ['Working set','Live context',C.tealPale,C.teal],
  ['Virtual memory','MemGPT / MemoryOS',C.violetPale,C.violet],
  ['External storage','RAG / persistent memory',C.violetPale,C.violet],
  ['System calls','Tool calls / MCP',C.sand,C.ochre],
  ['Libraries / procedures','Agent Skills',C.sand,C.ochre],
  ['Scheduler / runtime','Agent harness / SGLang',C.bluePale,C.blue],
  ['Cache','KV cache / CacheBlend / SCR',C.sagePale,C.sage],
  ['Page replacement','Context selection / compaction',C.tealPale,C.teal],
  ['Memory protection','Provenance / permissions / trust',C.coralPale,C.coral],
 ];
 addText(s,'COMPUTER SYSTEMS',0.9,1.52,4.3,0.25,{size:9,color:C.muted,bold:true,charSpacing:0.7});
 addText(s,'AGENT SYSTEMS',7.15,1.52,4.7,0.25,{size:9,color:C.muted,bold:true,charSpacing:0.7});
 rows.forEach((r,i)=>{
   const y=1.85+i*0.43;
   rect(s,0.82,y,4.45,0.34,r[2],r[3],{lineWidth:0.8}); addText(s,r[0],0.96,y+0.015,4.17,0.3,{size:10.5,color:C.ink,bold:true});
   line(s,5.36,y+0.17,6.98,y+0.17,C.sand,0.85,'dash');
   rect(s,7.08,y,5.34,0.34,r[2],r[3],{lineWidth:0.8}); addText(s,r[1],7.22,y+0.015,5.05,0.3,{size:10.5,color:C.ink,bold:true});
 });
 takeaway(s,'Analogy, not equivalence: token contexts, KV states, and OS memory have different mechanics.',6.55);
 source(s,'MemGPT · PagedAttention · SGLang · MCP / Agent Skills · CLM');
 notes(s,'I want to close the main argument by returning to the operating-system analogy. The LLM is the compute engine, while its live context behaves like a working set. MemGPT and MemoryOS give us memory-hierarchy analogies; RAG and persistent memory serve as external stores. Tool calls and MCP resemble system-call interfaces, and Skills package reusable procedures. SGLang provides execution-runtime mechanisms, while PagedAttention, CacheBlend, and SCR address different kinds of cache allocation and reuse. Finally, provenance and permissions play a role similar to memory protection. The analogy is useful because it highlights the responsibilities of a context runtime, but it is not a literal equivalence: language-model contexts, KV states, and OS memory have different semantics and guarantees. CLM is best understood as a process taking greater responsibility for its working set, not as a replacement for the operating system or serving runtime. This table is the conceptual map; the final slide returns to the motivating scaling question and states the takeaway without introducing new material.');
}
// slide 45 — final thesis
{
 const s=pptx.addSlide(); s.background={color:C.dark};
 addText(s,'THE SYSTEMS QUESTION',0.75,0.68,5.2,0.28,{size:9,color:'A6C9C5',bold:true,charSpacing:1.3});
 pill(s,'PRESENTER SYNTHESIS',9.85,0.62,2.70,'2A4B58','F9F7F2');
 addText(s,'What exactly\nare we scaling?',0.75,1.42,7.4,1.7,{size:40,color:C.darkText,bold:true});
 const steps=[['01','The model computes',C.blue],['02','The agent accumulates and transforms state',C.violet],['03','The context runtime chooses what survives, what is recomputed, and what is trusted',C.teal]];
 steps.forEach((a,i)=>{
   const y=3.55+i*0.66;
   addText(s,a[0],0.88,y,0.43,0.25,{size:10,color:a[2],mono:true,bold:true});
   addText(s,a[1],1.48,y-0.04,10.45,0.38,{size:i===2?16:17,color:C.darkText,bold:i===2});
 });
 line(s,0.86,5.76,12.0,5.76,'47606D',0.9);
 addText(s,'The challenge is not only to enlarge the context window, but to manage the context that enters it.',0.88,6.0,11.4,0.56,{size:16,color:'A6C9C5',bold:true});
 addText(s,'45',12.20,7.13,0.45,0.18,{size:8,color:'A6C9C5',mono:true,align:'right'});
 notes(s,'This is the final answer to the question posed near the start. The model computes, but an agent accumulates and transforms state across many inference steps. The context runtime determines which information is active, how context edits affect cached computation, and which actions are permitted. CLM proposes that part of the context-management policy can move from the harness into model behavior; it does not remove the need for an efficient serving system or outer-system safety controls. The key systems question is therefore not merely how much context a model can accept, but how to manage that context at the right quality, cost, and level of control. I would end here without adding a “thank you” slide, and take questions from this point.');
}
// slide 46 references — context, memory, CLM
{
 const s=newSlide('References','Research foundations · Context and memory',46,{subtitle:'Core papers underpinning the motivation and model-side context-management progression.'});
 const left=[
  ['Lewis et al. (2020)','Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks','https://arxiv.org/abs/2005.11401'],
  ['Liu et al. (2024)','Lost in the Middle: How Language Models Use Long Contexts','https://aclanthology.org/2024.tacl-1.9/'],
  ['Packer et al. (2023)','MemGPT: Towards LLMs as Operating Systems','https://arxiv.org/abs/2310.08560'],
 ];
 const right=[
  ['Kang et al. (2025)','Memory OS of AI Agent (MemoryOS)','https://aclanthology.org/2025.emnlp-main.1318/'],
  ['Zhang, Kraska & Khattab (2025)','Recursive Language Models','https://arxiv.org/abs/2512.24601'],
  ['Shao et al. (2026)','Context Language Models · arXiv:2609.37725 · v1','https://arxiv.org/abs/2609.37725'],
 ];
 function refcol(arr,x){arr.forEach((r,i)=>{const y=1.62+i*1.55;rect(s,x,y,5.85,1.28,C.surface,C.sand,{lineWidth:0.8});addText(s,r[0],x+0.16,y+0.1,5.48,0.22,{size:9,color:C.teal,bold:true});addText(s,r[1],x+0.16,y+0.35,5.48,0.37,{size:11.2,color:C.ink,bold:true});addText(s,r[2],x+0.16,y+0.82,5.48,0.26,{size:8,color:C.blue});});}
 refcol(left,0.72);refcol(right,6.78);
 addText(s,'Full links and figure-source notes are retained in the asset map and speaker notes.',0.84,6.53,11.5,0.25,{size:9,color:C.muted,italic:true});
 notes(s,'These references establish the problem progression: RAG externalizes knowledge; Lost in the Middle motivates attention to effective context use; MemGPT and MemoryOS explore memory hierarchies; Recursive Language Models inspect very large inputs from an external environment; and Context Language Models proposes model-controlled transformations of live context. CLM is a recent arXiv preprint, so it is treated here as emerging evidence rather than established consensus.');
}
// slide 47 references — execution, security, measurement and alternative cache design
{
 const s=newSlide('References','Research foundations · Execution, security, and evaluation',47,{subtitle:'Systems mechanisms and supporting guidance for the critical-evaluation section.'});
 const refs=[
  ['Zheng et al. (2024)','SGLang: Efficient Execution of Structured Language Model Programs · NeurIPS 2024','https://proceedings.neurips.cc/paper_files/paper/2024/hash/724be4472168f31ba1c9ac630f15dec8-Abstract-Conference.html'],
  ['Kwon et al. (2023)','Efficient Memory Management for Large Language Model Serving with PagedAttention · SOSP 2023','https://arxiv.org/abs/2309.06180'],
  ['Yao et al. (2025)','CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion · EuroSys 2025','https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/'],
  ['Debenedetti et al. (2024)','AgentDojo: Prompt-injection evaluation for tool-using agents · NeurIPS 2024','https://arxiv.org/abs/2406.13352'],
  ['OWASP (living guidance)','Top 10 for LLM Applications: Prompt Injection and Excessive Agency','https://owasp.org/www-project-top-10-for-large-language-model-applications/'],
  ['NIST (2024)','AI Risk Management Framework: Generative AI Profile','https://doi.org/10.6028/NIST.AI.600-1'],
  ['AWS Prescriptive Guidance','Event Sourcing Pattern: immutable history and state reconstruction','https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html'],
  ['Wang & Liu (2026)','Memory as a cache: Exact context reuse and deletion by construction (SMem), arXiv preprint','https://arxiv.org/abs/2609.32395'],
 ];
 refs.forEach((r,i)=>{const col=i%2,row=Math.floor(i/2),x=0.72+col*6.05,y=1.42+row*1.24;rect(s,x,y,5.82,1.05,C.surface,C.sand,{lineWidth:0.8});addText(s,r[0],x+0.14,y+0.06,5.52,0.18,{size:8.3,color:C.teal,bold:true});addText(s,r[1],x+0.14,y+0.28,5.52,0.37,{size:9.1,color:C.ink,bold:true,valign:'top'});addText(s,r[2],x+0.14,y+0.72,5.52,0.20,{size:7.1,color:C.blue,valign:'top'});});
 addText(s,'Current standards / guidance should be rechecked before deployment; these sources support the design principles, not direct CLM benchmark claims.',0.84,6.60,11.5,0.23,{size:8.5,color:C.muted,italic:true});
 notes(s,'Supporting references for the systems critique: SGLang and PagedAttention establish the serving/runtime context; CacheBlend explores reuse from multiple cached chunks; AgentDojo evaluates prompt injection in tool-using agents; OWASP and the NIST Generative AI Profile provide security and risk-management guidance; event sourcing is an established pattern for preserving an immutable state-change history; and SMem is a very recent preprint proposing a different representation with more exact composability/deletion properties and its own quality trade-offs. These sources support general principles and alternative research directions, but they do not directly prove that any proposed mitigation here solves the CLM-specific risks.');
}

// Validate slide count and write.
if (pptx._slides.length !== 47) throw new Error(`Expected 47 slides, got ${pptx._slides.length}`);
pptx.writeFile({ fileName: '/mnt/data/context_atlas_updated_deck.pptx' });
