import pathlib
OUT = pathlib.Path(__file__).resolve().parent / 'src' / 'pages'

CASES = {
 'left-handed-giant': dict(name='Left Handed Giant', short='Left Handed Giant', city='Bristol', pct='27',
   site='Bristol brewery <span class="ph">[and taproom: confirm]</span>',
   plant='<span class="ph">[Glycol chiller, compressors, HLT heating, cold room]</span>',
   summary='<span class="ph">[One line from the plant room: the main waste found, who on site or which contractor fixed it, and that the brewery paid nothing up front]</span>',
   find_ref='<span class="ph">[e.g. chiller holding a lower glycol set point than the tanks needed, running through the night]</span>',
   find_air='<span class="ph">[e.g. compressor running unloaded outside packaging hours; leaks on the line]</span>',
   find_heat='<span class="ph">[e.g. HLT elements reheating water that wasn\'t used until the next brew day]</span>',
   who='site engineer, head brewer or operations lead',
   p_ref=('EMAIL → REFRIGERATION CONTRACTOR · ILLUSTRATIVE','Glycol chiller: supply set point is colder than the fermenters need, and the chiller ran at full load all night. Raise the set point at your PPM visit on Friday. No call-out needed.'),
   p_air=('WHATSAPP → PACKAGING LEAD · ILLUSTRATIVE','Compressor 1 ran unloaded for 6 hours after the canning line stopped on Monday. Switch it off when packaging ends, or ask the electrician to fit a timer.'),
   p_heat=('DASHBOARD → BREWHOUSE · ILLUSTRATIVE','HLT elements reheated water on Saturday and Sunday, but the next brew is Thursday. Set the HLT timer to start on Wednesday evening.')),
 'northern-monk': dict(name='Northern Monk', short='Northern Monk', city='Leeds', pct='12',
   site='Leeds brewery <span class="ph">[Which site or sites were monitored]</span>',
   plant='<span class="ph">[List each machine monitored: chillers, compressors, heating, cold rooms]</span>',
   summary='<span class="ph">[One line from the plant room: the biggest waste found at Northern Monk, who on site or which contractor fixed it, and that the brewery paid nothing up front]</span>',
   find_ref='<span class="ph">[What the refrigeration data showed: set points, night and weekend running, defrosts, short-cycling]</span>',
   find_air='<span class="ph">[What the compressed air data showed: unloaded running, leaks, pressure set higher than needed]</span>',
   find_heat='<span class="ph">[What the heating data showed: when the HLT or hot water heated against when it was used]</span>',
   who='site engineer, head brewer or operations lead',
   p_ref=('EMAIL → REFRIGERATION CONTRACTOR · ILLUSTRATIVE','Cold room evaporator: defrosts still run on the commissioning schedule, 4 a day, including weekends when the room is not opened. Review the defrost settings at the Monday service visit.'),
   p_air=('WHATSAPP → MAINTENANCE ENGINEER · ILLUSTRATIVE','Compressor pressure is set higher than the packaging line needs. Lower the set point before the Thursday canning run, and check the line for leaks while it is down.'),
   p_heat=('DASHBOARD → BREWHOUSE · ILLUSTRATIVE','Hot water tank held at temperature from Friday afternoon to Monday morning with no hot water drawn. Switch it off out of hours from Friday.')),
 'siren': dict(name='Siren Craft Brew', short='Siren', city='Reading', pct='11',
   site='Reading brewery <span class="ph">[Site name and what is on it: brewhouse, packaging, taproom]</span>',
   plant='<span class="ph">[List each machine monitored: chillers, compressors, heating, cold rooms]</span>',
   summary='<span class="ph">[One line from the plant room: the biggest waste found at Siren, who on site or which contractor fixed it, and that the brewery paid nothing up front]</span>',
   find_ref='<span class="ph">[What the refrigeration data showed: set points, night and weekend running, defrosts, short-cycling]</span>',
   find_air='<span class="ph">[What the compressed air data showed: unloaded running, leaks, pressure set higher than needed]</span>',
   find_heat='<span class="ph">[What the heating data showed: when the HLT or hot water heated against when it was used]</span>',
   who='site engineer, head brewer or operations lead',
   p_ref=('EMAIL → SITE ENGINEER · ILLUSTRATIVE','Chillers 1 and 2 are short-cycling overnight and taking turns to carry a light load. Ask the refrigeration contractor to check the staging at the next PPM.'),
   p_air=('WHATSAPP → SHIFT LEAD · ILLUSTRATIVE','Compressor ran from 06:00 Saturday to 22:00 Sunday with no packaging booked. A leak on the keg line is likely: tag it for the next maintenance day.'),
   p_heat=('DASHBOARD → BREWHOUSE · ILLUSTRATIVE','HLT reheated at 05:00 on Wednesday, but mash-in is Friday. Move the heating start to Thursday night.')),
}
ORDER = ['left-handed-giant','northern-monk','siren']

def other_cards(slug):
    out=[]
    for s in ORDER:
        if s==slug: continue
        c=CASES[s]
        out.append(f'<a class="card" href="case-{s}.html"><span class="tag">Brewery · {c["city"]}</span><span class="num mt24" style="display:block">{c["pct"]}%</span><h3>How {c["short"]} cut its whole-site electricity by {c["pct"]}%</h3><span class="more">Read the case study →</span></a>')
    return '\n'.join(out)

def page(slug):
    c=CASES[slug]; n=c['short']; full=c['name']; pct=c['pct']
    extra_lhg = slug=='left-handed-giant'
    site_ph = ('<span class="ph">[What the site brews, how many hectolitres a year, how many shifts it runs, and why the team wanted to cut energy]</span>' if extra_lhg
      else f'<span class="ph">[What {n} brews, how many hectolitres a year, how many shifts it runs, and why the team wanted to cut energy]</span>')
    site_ph += f' <span class="ph">[Who looks after the plant at {n}: an in-house engineer, the head brewer, or contractors on PPM contracts]</span>'
    pr = lambda k: f'<div class="prompt light mt24"><div class="mono">{c[k][0]}</div><p>{c[k][1]}</p></div>'
    return f'''<!--
title: How {n} cut its whole-site electricity by {pct}% | Fettl case study
description: {full} in {c["city"]} cut whole-site electricity by {pct}%, measured on Fettl's own meters against a baseline taken before any change. The brewery paid nothing up front.
nav: results
-->
<style>
.cs-hero-num .num{{font-size:clamp(96px,12vw,168px)}}
.cs-hero-num p.big{{font-size:19px;font-weight:600;color:#fff;margin-top:14px}}
.cs-find h3{{font-size:21px}}
.cs-find .prompt{{max-width:none}}
.cs-find .prompt.light p{{color:var(--ink)}}
.cs-share{{align-self:flex-start}}
.cs-cost{{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:640px){{.cs-cost{{grid-template-columns:1fr}}.cs-tbl table.tbl{{min-width:0;font-size:14px}}.cs-tbl .tbl th,.cs-tbl .tbl td{{padding:12px 10px}}}}
.cs-total td{{font-weight:700}}
.cs-more a.card .tag{{align-self:flex-start}}
</style>

<section class="hero grain dots">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="results.html">Results</a><span aria-hidden="true">/</span><span>{n}</span></nav>
<div class="hero-split">
<div>
<p class="eyebrow mt24">Case study · Brewery · {c["city"]}</p>
<h1 class="disp h1">How {n} cut its whole-site electricity by <span class="hl">{pct}%</span></h1>
<p class="lead">{c["summary"]}</p>
<div class="btns"><a class="btn btn-dark" href="contact.html">Check if your site qualifies</a><a class="btn btn-light" href="results.html">All results</a></div>
</div>
<div class="card green cs-hero-num">
<span class="num">{pct}%</span>
<p class="big">less electricity across the whole site</p>
<p>Measured on Fettl meters against the baseline: how much the site used before any change.</p>
</div>
</div>
</section>

<section class="sec paper band">
<div class="cols wide-left">
<div class="photo" data-reveal>Photo: {n} brewhouse or plant room</div>
<div data-reveal>
<p class="eyebrow">At a glance</p>
<dl class="facts mt24" style="grid-template-columns:1fr">
<div><dt>Site</dt><dd>{c["site"]}</dd></div>
<div><dt>Plant monitored</dt><dd>{c["plant"]}</dd></div>
<div><dt>Fitting</dt><dd>Fitted by Fettl without stopping production. <span class="ph">[How long fitting took]</span></dd></div>
<div><dt>Monitoring since</dt><dd><span class="ph">[Month year]</span></dd></div>
<div><dt>Prompts handled by</dt><dd><span class="ph">[Who on site handled the prompts: job title]</span></dd></div>
<div><dt>Team time</dt><dd><span class="ph">[Hours a month spent on prompts]</span></dd></div>
<div><dt>Saving a year</dt><dd><span class="ph">[kWh]</span> · £<span class="ph">[amount]</span></dd></div>
<div><dt>Paid up front</dt><dd>Nothing</dd></div>
</dl>
</div>
</div>
</section>

<section class="sec">
<div class="cols">
<div>
<p class="eyebrow">The site</p>
<h2 class="disp h2">Where a brewery's <span class="green-t">power goes</span></h2>
<div class="prose mt24">
<p>In a brewery, three kinds of plant use most of the electricity. Refrigeration: the glycol chiller that cools fermenters, conditioning tanks and cold rooms. Compressed air, for packaging and the brewhouse. Electric heating in the hot liquor tank (HLT).</p>
<p>{site_ph}</p>
</div>
<a class="link mt24" style="display:inline-block" href="refrigeration.html">How we monitor refrigeration →</a>
</div>
<div class="card paper cs-share" data-reveal>
<p class="mono small muted">SHARE OF SITE ELECTRICITY USED FOR REFRIGERATION</p>
<div class="mt24">
<div class="bar-row"><div class="lbl"><span><b>Breweries</b></span><span class="mono">35%</span></div><div class="bar"><i data-w="35%"></i></div></div>
<div class="bar-row"><div class="lbl"><span>Chilled ready meals</span><span class="mono">50%</span></div><div class="bar"><i data-w="50%"></i></div></div>
<div class="bar-row"><div class="lbl"><span>Liquid milk processing</span><span class="mono">25%</span></div><div class="bar"><i data-w="25%"></i></div></div>
</div>
<p class="small muted mt24">Source: Carbon Trust Networks Project (2007); European Commission Joint Research Centre, best environmental management practice for the food and beverage sector.</p>
</div>
</div>
</section>

<section class="sec grain dk tech">
<p class="eyebrow">What we found</p>
<h2 class="disp h2">Fitted without <span class="mint-t">stopping production</span></h2>
<p class="lead">Fettl fitted sensors to each big machine while {n} kept brewing and packaging. Within <span class="ph">[N weeks]</span> the agent, Fettl's monitoring software, showed where the waste was and sent prompts like these.</p>
<div class="grid mt48 cs-find" data-reveal>
<div class="card"><span class="tag dark">Refrigeration</span><h3 class="mt16">{c["find_ref"]}</h3>
{pr('p_ref')}</div>
<div class="card"><span class="tag dark">Compressed air</span><h3 class="mt16">{c["find_air"]}</h3>
{pr('p_air')}</div>
<div class="card"><span class="tag dark">Electric heating</span><h3 class="mt16">{c["find_heat"]}</h3>
{pr('p_heat')}</div>
</div>
<p class="small mt24" style="color:var(--on-dark2)">Prompts are illustrative examples of the format, not messages sent at {n}. Each one names the machine, the fault, the fix, who does it and when. <span class="ph">[The real prompts {n} received, if the brewery agrees to share them]</span></p>
</section>

<section class="sec">
<div class="cols wide-left">
<div>
<p class="eyebrow">What changed</p>
<h2 class="disp h2">Their team and contractor <span class="hl">made the changes</span></h2>
<p class="lead">Fettl never changes plant settings itself. The brewery's own staff and its existing contractors made each fix, often at visits it already pays for.</p>
</div>
<ol class="tl" data-reveal>
<li class="on"><p class="when">Fettl</p><h3>Sensors fitted</h3><p>Fettl fitted the sensors on their own connection, off the brewery's IT network. Fitting the sensors did not change the BMS or any plant settings. <span class="ph">[Any RAMS, permits or isolations needed for fitting]</span></p></li>
<li class="on"><p class="when">Brewery's own team</p><h3>Prompts handled on site</h3><p><span class="ph">[Who on site handled the prompts, what they changed themselves (timers, set points, valves), and hours a month spent on prompts]</span></p></li>
<li class="on"><p class="when">Refrigeration contractor</p><h3>Fixes at service visits</h3><p><span class="ph">[Which fixes were done at an existing service visit, which needed a call-out, and any extra charge]</span></p></li>
<li><p class="when">Fettl's engineers</p><h3>Checked before sending</h3><p><span class="ph">[What Fettl's engineers checked before each prompt went out, and what they advised the contractor on]</span></p></li>
<li><p class="when">Time and cost</p><h3>What it took</h3><p><span class="ph">[How long each fix took, and whether any parts or kit were bought]</span></p></li>
</ol>
</div>
</section>

<section class="sec grain pine">
<div class="narrow mx" data-reveal>
<p class="eyebrow">In their words</p>
<p class="quote mt24">"<span class="ph">[Quote from the person at {n} who handled the prompts ({c["who"]}): what the prompts asked, how much of their time it took, and what they showed the MD]</span>"</p>
<p class="who" style="color:var(--on-dark2)"><span class="ph">[Name]</span>, <span class="ph">[Job title]</span>, {full}</p>
</div>
</section>

<section class="sec">
<p class="eyebrow">The result</p>
<h2 class="disp h2">Whole-site electricity <span class="green-t">down {pct}%</span></h2>
<p class="lead">Each machine and the whole site, before and after, on the same Fettl meters.</p>
<div class="tbl-wrap cs-tbl mt48" data-reveal>
<table class="tbl">
<thead><tr><th>Plant</th><th class="r">Before (kWh/yr)</th><th class="r">After (kWh/yr)</th><th class="r us">Change</th></tr></thead>
<tbody>
<tr><td>Refrigeration</td><td class="r"><span class="ph">[ ]</span></td><td class="r"><span class="ph">[ ]</span></td><td class="r us"><span class="ph">[ ]</span></td></tr>
<tr><td>Compressed air</td><td class="r"><span class="ph">[ ]</span></td><td class="r"><span class="ph">[ ]</span></td><td class="r us"><span class="ph">[ ]</span></td></tr>
<tr><td>Electric heating</td><td class="r"><span class="ph">[ ]</span></td><td class="r"><span class="ph">[ ]</span></td><td class="r us"><span class="ph">[ ]</span></td></tr>
<tr class="cs-total"><td>Whole site</td><td class="r"><span class="ph">[ ]</span></td><td class="r"><span class="ph">[ ]</span></td><td class="r us">−{pct}%</td></tr>
</tbody>
</table>
</div>
</section>

<section class="sec paper band">
<div class="cols">
<div data-reveal>
<p class="eyebrow">How we measured it</p>
<h2 class="disp h3 mt16">Our meters, before and after</h2>
<p class="mt16 muted">Fettl's own meters on each machine and on the site supply. The baseline is how much each one used before any change.</p>
<dl class="facts mt24" style="grid-template-columns:1fr 1fr">
<div><dt>Baseline period</dt><dd><span class="ph">[Start date to end date]</span></dd></div>
<div><dt>Comparison period</dt><dd><span class="ph">[Start date to end date]</span></dd></div>
<div style="grid-column:1/-1"><dt>Output and weather</dt><dd><span class="ph">[How brewing volume and outside temperature were accounted for]</span></dd></div>
<div style="grid-column:1/-1"><dt>Report for the MD</dt><dd><span class="ph">[What {n} showed its MD or finance director: the energy report, kWh and £ by machine, and how often]</span></dd></div>
</dl>
</div>
<div data-reveal>
<p class="eyebrow">What it cost the brewery</p>
<h2 class="disp h3 mt16">Nothing up front</h2>
<p class="mt16 muted">Nothing to buy, so no capital request. Under the 50/50 model, Fettl invoices half the verified saving, after it is made.</p>
<div class="grid gap0 cs-cost mt24">
<div class="card"><p class="mono small muted">Verified saving</p><p class="disp h3 mt8">£<span class="ph">[ ]</span></p></div>
<div class="card"><p class="mono small muted">Fettl invoiced</p><p class="disp h3 mt8">£<span class="ph">[ ]</span></p></div>
<div class="card mint"><p class="mono small green-t">{n} kept</p><p class="disp h3 mt8">£<span class="ph">[ ]</span></p></div>
</div>
<a class="link mt24" style="display:inline-block" href="pricing.html">How the 50/50 works →</a>
</div>
</div>
</section>

<section class="sec">
<p class="eyebrow">More brewery results</p>
<h2 class="disp h2">Two more <span class="green-t">brewery sites</span></h2>
<div class="grid g2 cs-more mt48" data-reveal>
{other_cards(slug)}
</div>
</section>
'''

for s in ORDER:
    (OUT/f'case-{s}.html').write_text(page(s))
