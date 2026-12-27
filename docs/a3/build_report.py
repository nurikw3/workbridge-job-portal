#!/usr/bin/env python3
"""Build minimalist monochrome academic docs/a3/report.html."""
import base64
from html import escape
from pathlib import Path

ROOT = Path("/Users/nurasyk/.gemini/antigravity/scratch/job-portal-a3")
DOCS = ROOT / "docs" / "a3"
SAMPLES = ROOT / "data" / "samples"

logo_b64 = base64.b64encode((DOCS / "aitu_logo.png").read_bytes()).decode("ascii")
logo_uri = f"data:image/png;base64,{logo_b64}"

erd_svg = (DOCS / "erd.svg").read_text(encoding="utf-8")
crd_svg = (DOCS / "crd.svg").read_text(encoding="utf-8")

sample_companies = escape((SAMPLES / "companies.json").read_text(encoding="utf-8").strip())
sample_vacancies = escape((SAMPLES / "vacancies.json").read_text(encoding="utf-8").strip())
sample_candidates = escape((SAMPLES / "candidates.json").read_text(encoding="utf-8").strip())
sample_applications = escape((SAMPLES / "applications.json").read_text(encoding="utf-8").strip())

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Assignment 3 — Data Modeling: WorkBridge Job Portal</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 10.5mm 13mm 11.5mm 13mm;
    @bottom-left {{
      content: "Assignment 3 — WorkBridge Job Portal (Topic #11)";
      font-family: Georgia, "Times New Roman", serif;
      font-size: 7pt;
      color: #555555;
    }}
    @bottom-right {{
      content: counter(page) " / " counter(pages);
      font-family: Georgia, "Times New Roman", serif;
      font-size: 7pt;
      color: #555555;
    }}
  }}
  @page :first {{
    margin: 22mm 22mm 20mm 22mm;
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 8.2pt;
    line-height: 1.32;
    color: #111111;
    background: #ffffff;
    margin: 0;
    padding: 0;
  }}

  /* Title Page — plain academic cover */
  .title-page {{
    height: 252mm;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    text-align: center;
    page-break-after: always;
  }}
  .tp-top {{
    font-size: 10.5pt;
    letter-spacing: 0.04em;
    color: #333333;
    margin-bottom: 22mm;
  }}
  .tp-top strong {{
    display: block;
    font-size: 12pt;
    color: #111111;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 4px;
  }}
  .tp-center {{
    padding: 0 8mm;
  }}
  .tp-kicker {{
    font-size: 9.5pt;
    color: #444444;
    margin-bottom: 10px;
  }}
  .tp-title {{
    font-size: 24pt;
    line-height: 1.22;
    font-weight: 700;
    color: #111111;
    margin: 0 0 12px 0;
    border: none;
    padding: 0;
  }}
  .tp-rule {{
    width: 48mm;
    border: none;
    border-top: 1px solid #111111;
    margin: 14px auto;
  }}
  .tp-subtitle {{
    font-size: 11pt;
    color: #333333;
    line-height: 1.5;
    margin: 0 auto;
    max-width: 138mm;
    font-style: italic;
  }}
  .tp-meta {{
    width: 142mm;
    margin: 0 auto;
    border-top: 1px solid #111111;
    border-bottom: 1px solid #111111;
    padding: 12px 0;
    font-size: 9.5pt;
    text-align: left;
  }}
  .tp-meta table {{
    margin: 0;
    border: none;
    font-size: 9.5pt;
  }}
  .tp-meta td {{
    border: none;
    padding: 2.5px 6px;
    background: none !important;
  }}
  .tp-meta td.lbl {{
    width: 38%;
    color: #444444;
    font-weight: 700;
  }}
  .tp-bottom {{
    font-size: 9pt;
    color: #444444;
  }}

  /* Headings */
  h1 {{
    font-size: 13.5pt;
    font-weight: 700;
    color: #111111;
    border-bottom: 1px solid #111111;
    padding-bottom: 3px;
    margin: 0 0 8px 0;
    page-break-after: avoid;
  }}
  h2 {{
    font-size: 10pt;
    font-weight: 700;
    color: #111111;
    margin: 9px 0 3px 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 8.8pt;
    font-weight: 700;
    color: #111111;
    margin: 7px 0 2px 0;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 5px 0;
    text-align: left;
  }}
  ul {{
    margin: 2px 0 5px 0;
    padding-left: 16px;
  }}
  li {{
    margin-bottom: 2px;
  }}
  code {{
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 7.4pt;
    color: #111111;
  }}

  /* Booktabs-style tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 3px 0 5px 0;
    font-size: 7.3pt;
    line-height: 1.24;
    border-top: 1px solid #222222;
    border-bottom: 1px solid #222222;
  }}
  th {{
    background: #f4f4f4;
    color: #111111;
    font-weight: 700;
    text-align: left;
    padding: 2.8px 4.5px;
    border-bottom: 1px solid #444444;
  }}
  td {{
    padding: 2.3px 4.5px;
    border-bottom: 0.5px solid #d4d4d4;
    vertical-align: top;
  }}
  tr:last-child td {{
    border-bottom: none;
  }}
  table.compact td, table.compact th {{
    padding: 1.8px 4px;
    font-size: 6.95pt;
    line-height: 1.19;
  }}

  /* Code / JSON blocks — flat light gray */
  pre {{
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 5.6pt;
    line-height: 1.18;
    background: #fafafa;
    border: 0.75px solid #cccccc;
    padding: 4px 6px;
    margin: 2.5px 0 4px 0;
    white-space: pre-wrap;
    word-break: break-word;
    color: #111111;
    page-break-inside: avoid;
  }}
  pre.sample-cols {{
    font-size: 5.15pt;
    line-height: 1.12;
    columns: 2;
    column-gap: 14px;
    column-rule: 0.5px solid #e0e0e0;
  }}
  pre.query {{
    font-size: 6.35pt;
    line-height: 1.22;
    padding: 4.5px 7px;
  }}

  /* Plain two-column comparison */
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin: 3px 0 6px 0;
  }}
  .col-label {{
    font-size: 7.5pt;
    font-weight: 700;
    color: #111111;
    margin: 0 0 2px 0;
  }}

  /* Diagrams */
  .diagram-wrap {{
    margin: 5px 0 6px 0;
    padding: 0;
    background: #ffffff;
    page-break-inside: avoid;
  }}
  .diagram-wrap svg {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .caption {{
    font-size: 7.4pt;
    color: #444444;
    text-align: center;
    margin-top: 3px;
    font-style: italic;
  }}

  /* Clean text blocks for notes & relationships */
  .note {{
    font-size: 7.6pt;
    line-height: 1.3;
    color: #222222;
    border-left: 1.5px solid #444444;
    padding: 2px 0 2px 8px;
    margin: 4px 0 6px 0;
    page-break-inside: avoid;
  }}
  .rel-item {{
    margin: 0 0 6px 0;
    padding-bottom: 4px;
    border-bottom: 0.5px solid #e0e0e0;
    font-size: 7.85pt;
    line-height: 1.3;
    page-break-inside: avoid;
  }}
  .rel-item:last-of-type {{
    border-bottom: none;
  }}
  .meta-line {{
    font-size: 7.25pt;
    color: #333333;
    margin: 2px 0 3px 0;
  }}
  .section-break {{
    page-break-before: always;
  }}
</style>
</head>
<body>

<!-- ==================== TITLE PAGE ==================== -->
<div class="title-page">
  <div class="tp-top">
    <img src="{logo_uri}" alt="Astana IT University" style="height:26mm; width:auto; display:block; margin:0 auto 10px auto; filter:grayscale(100%) contrast(1.08);">
    Advanced Databases (NoSQL)
  </div>

  <div class="tp-center">
    <div class="tp-kicker">Assignment 3 · Data Modeling — How to Think in Documents</div>
    <h1 class="tp-title">WorkBridge Job Portal:<br>MongoDB Document Data Model</h1>
    <hr class="tp-rule">
    <p class="tp-subtitle">
      Topic #11 · Job Portal. A five-step workload-driven schema design covering application
      operations, conceptual ERD, MongoDB CRD, collection schemas, design patterns,
      query verification, and relational comparison.
    </p>
  </div>

  <div style="margin-top:auto;">
    <div class="tp-meta">
      <table>
        <tr><td class="lbl">Student Name</td><td>Nurassyl Beisenbek</td></tr>
        <tr><td class="lbl">Group</td><td>BDA-2508</td></tr>
        <tr><td class="lbl">Instructor</td><td>Sakhipov Aivar</td></tr>
        <tr><td class="lbl">Course</td><td>Advanced Databases (NoSQL), 1st Attestation (Week 4)</td></tr>
        <tr><td class="lbl">Topic</td><td>#11 — Job Portal</td></tr>
        <tr><td class="lbl">Repository</td><td style="white-space:nowrap;">https://github.com/nurikw3/workbridge-job-portal</td></tr>
      </table>
    </div>
    <p class="tp-bottom" style="margin-top:16px;">December 27, 2026</p>
  </div>
</div>

<!-- ==================== PAGE 2: STEP 1 ==================== -->
<h1>Step 1. Evaluate the Application Workload</h1>

<h2>1.1 System Scenario — WorkBridge Job Portal</h2>
<p>
  <strong>WorkBridge</strong> is a regional job portal connecting job seekers (candidates) with company recruiters across
  Kazakhstan and Central Asia. Candidates primarily search and filter active vacancies, inspect full vacancy pages,
  bookmark roles for later review, and submit job applications. Recruiters publish and maintain vacancies, track incoming
  applications by hiring stage, and schedule multi-round interviews with attached feedback. Because candidates immediately
  abandon slow search pages, sub-50 ms read latency for vacancy discovery and vacancy details drives retention and revenue.
  Conversely, losing a submitted application or double-booking an interview harms platform trust, so those writes require
  majority durability (<code>w: "majority"</code>) and strict uniqueness constraints.
</p>

<h2>1.2 Reasoned Data Size Estimates (Today → After 1 Year)</h2>
<p>
  All estimates reflect a growing regional portal in Kazakhstan assuming steady employer onboarding (~110 new companies/month)
  and candidate sign-ups (~10,000 new candidates/month). Document sizes assume UTF-8 text plus BSON field-name overhead.
</p>

<table>
  <thead>
    <tr>
      <th style="width:15%">Entity</th>
      <th style="width:12%">Docs Today</th>
      <th style="width:12%">Docs (Year 1)</th>
      <th style="width:10%">Avg Size</th>
      <th style="width:15%">Total (Today → Y1)</th>
      <th style="width:36%">Reasoning / Growth Assumption</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company</strong></td>
      <td>1,200</td>
      <td>2,500</td>
      <td>~1.8 KB</td>
      <td>2.2 MB → 4.5 MB</td>
      <td>Regional SMEs &amp; tech firms; ~110 new employers onboard per month. Low churn, slowly growing catalog.</td>
    </tr>
    <tr>
      <td><strong>Vacancy</strong></td>
      <td>12,000</td>
      <td>45,000</td>
      <td>~3.5 KB</td>
      <td>42.0 MB → 157.5 MB</td>
      <td>~10 active/recent vacancies per company today; ~18 historical + active per company after 12 months.</td>
    </tr>
    <tr>
      <td><strong>Candidate</strong></td>
      <td>80,000</td>
      <td>200,000</td>
      <td>~4.2 KB</td>
      <td>336 MB → 840 MB</td>
      <td>Active regional job seekers (+10k/month); includes profile text, skills, experience, education &amp; bookmarks.</td>
    </tr>
    <tr>
      <td><strong>Application</strong><br><span style="font-size:6.6pt;color:#444">(unbounded)</span></td>
      <td>300,000</td>
      <td>1,350,000</td>
      <td>~2.6 KB</td>
      <td>780 MB → 3.51 GB</td>
      <td>~25 applications/vacancy today; ~30/vacancy across 45,000 roles in Year 1. Grows continuously without limit.</td>
    </tr>
    <tr>
      <td><strong>Interview</strong><br><span style="font-size:6.6pt;color:#444">(embedded*)</span></td>
      <td>~100,000</td>
      <td>~450,000</td>
      <td>~0.45 KB<br>(subdoc)</td>
      <td>Included in<br><code>applications</code>*</td>
      <td>~20% of applications advance to interviews, averaging 1.5–2 rounds (max 6). *Size counted inside <code>applications</code> avg.</td>
    </tr>
  </tbody>
</table>
<p class="meta-line">
  <strong>Total working data (Year 1):</strong> ~4.51 GB uncompressed, fitting comfortably on a single replica set with hot indexes in RAM.
  <code>applications</code> is the unbounded collection driving long-term storage growth (~1.05M new documents/year).
</p>

<h2>1.3 Ranked Workload Operations (Most → Least Important)</h2>
<p>
  Operations are ranked strictly by business impact and hot-path frequency. Peak rates assume daytime recruiting hours
  (~3×–4× average load). Read latency targets govern what gets embedded or duplicated in Steps 2 and 4.
</p>

<table>
  <thead>
    <tr>
      <th style="width:4%">#</th>
      <th style="width:37%">Operation</th>
      <th style="width:7%">Type</th>
      <th style="width:14%">Frequency</th>
      <th style="width:24%">Requirement</th>
      <th style="width:14%">Model Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1</strong></td>
      <td>Search &amp; filter active vacancies by city, work mode, skills, salary range (sorted newest first)</td>
      <td>Read</td>
      <td>120/s peak<br>(~3.5M/day)</td>
      <td>&lt; 50 ms; slight staleness (few sec) acceptable</td>
      <td><code>vacancies</code> Ext. Ref &amp; compound index</td>
    </tr>
    <tr>
      <td><strong>2</strong></td>
      <td>View a single vacancy page with company summary (name, logo, verified badge) &amp; applicant count</td>
      <td>Read</td>
      <td>180/s peak<br>(~5.0M/day)</td>
      <td>&lt; 40 ms; single-document read, no join</td>
      <td><code>company</code> Ext. Ref + <code>stats.applicationsCount</code></td>
    </tr>
    <tr>
      <td><strong>3</strong></td>
      <td>Submit a new job application for a vacancy</td>
      <td>Write</td>
      <td>15/s peak<br>(~120k/day)</td>
      <td>Durable (<code>w: "majority"</code>); unique per (vacancy, candidate)</td>
      <td>Separate collection + unique compound index</td>
    </tr>
    <tr>
      <td><strong>4</strong></td>
      <td>Recruiter lists applications for one vacancy filtered by status, showing candidate summary &amp; interviews</td>
      <td>Read</td>
      <td>40/s peak<br>(~300k/day)</td>
      <td>&lt; 100 ms; fresh status &amp; interview schedule</td>
      <td><code>candidate</code> Ext. Ref + embedded <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>5</strong></td>
      <td>Candidate views “My Applications” dashboard with vacancy/company summary, status &amp; interviews</td>
      <td>Read</td>
      <td>35/s peak<br>(~280k/day)</td>
      <td>&lt; 100 ms; fresh status &amp; upcoming rounds</td>
      <td><code>vacancy</code> Ext. Ref + embedded <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>6</strong></td>
      <td>Schedule or update an interview round and advance application status</td>
      <td>Write</td>
      <td>5/s peak<br>(~25k/day)</td>
      <td>Durable (<code>w: "majority"</code>); atomic single-doc update</td>
      <td>Favors embedding <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>7</strong></td>
      <td>Candidate bookmarks or unbookmarks (saves) a vacancy</td>
      <td>Write</td>
      <td>20/s peak<br>(~180k/day)</td>
      <td>&lt; 80 ms; atomic <code>$addToSet</code> / <code>$pull</code></td>
      <td>Bounded <code>savedVacancyIds[]</code></td>
    </tr>
    <tr>
      <td><strong>8</strong></td>
      <td>View a company profile page with open vacancy count and list of active vacancies</td>
      <td>Read</td>
      <td>15/s peak<br>(~100k/day)</td>
      <td>&lt; 100 ms; slight staleness acceptable</td>
      <td>Computed <code>openVacanciesCount</code> + idx</td>
    </tr>
    <tr>
      <td><strong>9</strong></td>
      <td>Recruiter publishes, edits, or closes a vacancy</td>
      <td>Write</td>
      <td>400/day</td>
      <td>Durable (<code>w: "majority"</code>); updates open counter</td>
      <td>Low write rate; safe counter update</td>
    </tr>
    <tr>
      <td><strong>10</strong></td>
      <td>Company updates profile (name, logo URL, verified badge)</td>
      <td>Write</td>
      <td>30/day</td>
      <td>Durable; eventual consistency on copies OK</td>
      <td>Rare write justifies Ext. Ref fan-out</td>
    </tr>
  </tbody>
</table>

<p class="note">
  <strong>Workload summary:</strong> The hot-path read-to-write ratio exceeds <strong>15:1</strong> (Ops 1, 2, 4, 5 total ~370 reads/s at peak),
  while metadata mutations like renaming a company (Op 10, 30/day) are rare. Optimizing read locality via selective embedding
  and small Extended References cuts latency sharply at low write-amplification cost.
</p>

<!-- ==================== PAGE 3: STEP 2 (ERD + DECISIONS) ==================== -->
<div class="section-break"></div>
<h1>Step 2. Map Entities and Relationships</h1>

<h2>2.1 Conceptual Entity–Relationship Diagram (ERD)</h2>
<p>
  The conceptual ERD describes the WorkBridge domain independently of MongoDB. It contains five core entities
  (<code>Company</code>, <code>Vacancy</code>, <code>Candidate</code>, <code>Application</code>, and <code>Interview</code>),
  including one many-to-many relationship (<code>Candidate</code> saves <code>Vacancy</code>) and numeric ranges on every link.
  Editable draw.io files are stored in <code>docs/a3/erd.drawio</code> and <code>docs/a3/crd.drawio</code>.
</p>

<div class="diagram-wrap">
  {erd_svg}
  <div class="caption">Figure 1. Conceptual Entity–Relationship Diagram (ERD) of WorkBridge Job Portal — 5 entities, 5 relationships.</div>
</div>

<h2>2.2 Relationship-by-Relationship Modeling Decisions</h2>
<p>
  Each relationship is evaluated against the three questions from Yulia Genkina’s MongoDB talk:
  <em>(1) How often is the related data read together with the parent?</em>
  <em>(2) Is the related data queried independently or by its own fields?</em>
  <em>(3) Does the related data change often or independently of the parent?</em>
</p>

<p class="rel-item">
  <strong>1. Company — Vacancy (1:N, 0–200 vacancies per company) — Reference + Extended Reference.</strong>
  <em>Read together?</em> Yes — Op 1 (120/s) and Op 2 (180/s) display company name, logo, and verified badge beside every vacancy.
  <em>Queried independently?</em> Yes — vacancies are searched on their own fields (city, salary, skills, <code>publishedAt</code>).
  <em>Changes independently?</em> Yes — companies edit profiles (Op 10, 30/day) and recruiters publish vacancies (Op 9, 400/day) separately.
  <strong>Decision:</strong> Reference <code>companies</code> from <code>vacancies</code> and apply the Extended Reference pattern with
  <code>company: &#123; _id, name, logoUrl, verified &#125;</code> inside each vacancy.
</p>

<p class="rel-item">
  <strong>2. Vacancy — Application (1:N, 0–2,000 applications per vacancy) — Reference + Extended Reference + Computed.</strong>
  <em>Read together?</em> Only as a count on the vacancy page (Op 2, 180/s); individual applications show vacancy title, city, and company name on the candidate dashboard (Op 5, 35/s).
  <em>Queried independently?</em> Yes — recruiters filter applications by <code>status</code> and <code>appliedAt</code> (Op 4, 40/s), and candidates list their own applications (Op 5).
  <em>Changes independently?</em> Yes — applications arrive continuously (15/s peak) and move through hiring stages independently of vacancy edits.
  <strong>Decision:</strong> Keep <code>applications</code> in its own collection, reference <code>vacancies</code> with an Extended Reference
  (<code>vacancy: &#123; _id, title, city, companyName &#125;</code>), and store a Computed counter (<code>vacancies.stats.applicationsCount</code>) on the vacancy.
</p>

<p class="rel-item">
  <strong>3. Candidate — Application (1:N, 0–300 applications per candidate) — Reference + Extended Reference.</strong>
  <em>Read together?</em> Recruiters listing applicants (Op 4, 40/s) need name, headline, city, and core skills on each row, without full work history.
  <em>Queried independently?</em> Yes — candidates are updated and looked up independently of any single application.
  <em>Changes independently?</em> Yes — candidates edit skills, phone, or CV independently; applications keep the submitted <code>resumeUrl</code> snapshot.
  <strong>Decision:</strong> Reference <code>candidates</code> from <code>applications</code> and store an Extended Reference
  <code>candidate: &#123; _id, fullName, headline, city, skills[≤ 8] &#125;</code> so Op 4 avoids a <code>$lookup</code>.
</p>

<p class="rel-item">
  <strong>4. Application — Interview (1:N, 0–6 rounds per application, cap 10) — Embed.</strong>
  <em>Read together?</em> Almost always — Op 4 (40/s) and Op 5 (35/s) show interview rounds, dates, and outcomes directly inside each application card.
  <em>Queried independently?</em> Rarely in the core workload; interview updates always target a known application (Op 6, 5/s).
  <em>Changes independently?</em> No — scheduling an interview and advancing <code>application.status</code> happen together as one action.
  <strong>Decision:</strong> Embed <code>interviews[]</code> inside <code>applications</code> (capped at 10 rounds). Op 4/5 become single-collection reads and Op 6 updates round and status atomically.
</p>

<p class="rel-item">
  <strong>5. Candidate — Vacancy “saves” (M:N, 0–100 / candidate · 0–5,000 / vacancy) — Bounded ObjectId Array.</strong>
  <em>Read together?</em> Saved vacancy IDs are checked alongside the candidate session/profile to highlight bookmarks (Op 7, 20/s).
  <em>Queried independently?</em> Vacancies rarely ask for all 5,000 users who bookmarked them; queries start from the candidate.
  <em>Changes independently?</em> Bookmarks toggle frequently (<code>$addToSet</code> / <code>$pull</code>) without touching vacancy fields.
  <strong>Decision:</strong> Store an array of referenced ObjectIds on the bounded side — <code>candidates.savedVacancyIds[]</code>, capped at 100 entries (~1.2 KB max).
</p>

<!-- ==================== PAGE 4: CRD ==================== -->
<div class="section-break"></div>
<h2>2.3 Collection Relationship Diagram (CRD)</h2>
<p>
  Applying the decisions above to the five conceptual entities yields <strong>four MongoDB collections</strong>:
  <code>companies</code>, <code>vacancies</code>, <code>candidates</code>, and <code>applications</code>.
  <code>Interview</code> is embedded inside <code>applications.interviews[]</code>. Arrows point from the referencing collection
  to the referenced collection; dashed inner boxes mark embedded subdocuments/arrays, solid gray boxes mark Extended References,
  and dotted boxes mark Computed counters.
</p>

<div class="diagram-wrap">
  {crd_svg}
  <div class="caption">Figure 2. MongoDB Collection Relationship Diagram (CRD) — 4 collections, embedded arrays, Extended References, and Computed counters.</div>
</div>

<h2>2.4 ERD → CRD Summary Matrix</h2>
<table>
  <thead>
    <tr>
      <th style="width:19%">ERD Entity</th>
      <th style="width:20%">MongoDB Representation</th>
      <th style="width:21%">Relationship Strategy</th>
      <th style="width:40%">Primary Workload Justification (Step 1)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Company</strong></td>
      <td><code>companies</code> collection</td>
      <td>Parent (referenced by <code>vacancies</code>)</td>
      <td>Small, low-churn catalog (~2.5k docs); Op 8 reads profile + active roles; Op 10 rarely mutates.</td>
    </tr>
    <tr>
      <td><strong>Vacancy</strong></td>
      <td><code>vacancies</code> collection</td>
      <td>Ext. Ref to <code>companies</code>; Computed <code>stats</code></td>
      <td>Hottest read target (Op 1: 120/s, Op 2: 180/s); single-document reads with zero <code>$lookup</code>.</td>
    </tr>
    <tr>
      <td><strong>Candidate</strong></td>
      <td><code>candidates</code> collection</td>
      <td>Embedded CV arrays; M:N <code>savedVacancyIds[]</code></td>
      <td>Bounded profile sub-arrays read together; Op 7 toggles bookmarks atomically via <code>$addToSet</code>/<code>$pull</code>.</td>
    </tr>
    <tr>
      <td><strong>Application</strong></td>
      <td><code>applications</code> collection</td>
      <td>Ext. Ref to <code>vacancies</code> &amp; <code>candidates</code></td>
      <td>Unbounded growth (1.35M Y1 docs); Ops 3–6 need direct indexing by vacancy, candidate, and status.</td>
    </tr>
    <tr>
      <td><strong>Interview</strong></td>
      <td><code>applications.interviews[]</code></td>
      <td>1:N embedded array (0–6 typical, cap 10)</td>
      <td>Always read with application (Ops 4 &amp; 5); Op 6 updates round &amp; status atomically in one write.</td>
    </tr>
  </tbody>
</table>

<p class="note">
  <strong>Why the CRD differs from the ERD:</strong> A normalized 1:1 port would produce 5 entity tables plus 4 child/join tables
  (<code>saved_vacancies</code>, <code>vacancy_skills</code>, <code>candidate_experience</code>, <code>candidate_education</code>, etc. — 9 tables total).
  Here, <code>Interview</code> merges into <code>applications</code>, M:N bookmarks live as a bounded array on <code>candidates</code>,
  and small Extended References eliminate joins on the hottest ~375 reads/s.
</p>

<h2>2.5 Reference &amp; Sample Data Conventions</h2>
<p>
  All sample documents in <code>data/samples/*.json</code> (strict RFC 8259 MongoDB Extended JSON v2 using
  <code>&#123;"$oid": "..."&#125;</code> and <code>&#123;"$date": "..."&#125;</code>) and all Step 5 queries share the same linked IDs:
</p>
<ul style="font-size:7.9pt;">
  <li>Company <strong>SteppePay Technologies</strong>: <code>ObjectId("673a1e104b8e2c001a9c0001")</code></li>
  <li>Vacancy <strong>Senior Backend Engineer (Go / MongoDB)</strong>: <code>ObjectId("673a1f004b8e2c001a9c1001")</code></li>
  <li>Candidate <strong>Amina Nurlanova</strong>: <code>ObjectId("673a20104b8e2c001a9c2001")</code></li>
  <li>Application (status <code>"interview"</code>, 2 embedded rounds): <code>ObjectId("673a21004b8e2c001a9c3001")</code></li>
</ul>

<!-- ==================== PAGE 5: STEP 3 (COMPANIES & VACANCIES) ==================== -->
<div class="section-break"></div>
<h1>Step 3. Finalize Each Collection</h1>
<p>
  For each collection, the tables below list BSON types, required flags, and allowed values/ranges, followed by a valid
  realistic JSON sample, planned indexes tied to Step 1 operations, and a growth check against MongoDB’s 16 MB BSON limit.
</p>

<h2>3.1 Collection: <code>companies</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:23%">Field</th><th style="width:12%">BSON Type</th><th style="width:7%">Req.</th><th style="width:58%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>name</code></td><td>string</td><td>Yes</td><td>2–120 chars; non-empty display name</td></tr>
    <tr><td><code>slug</code></td><td>string</td><td>Yes</td><td>Unique URL-safe kebab-case (<code>^[a-z0-9-]+$</code>)</td></tr>
    <tr><td><code>industry</code></td><td>string</td><td>Yes</td><td>Enum: <code>FinTech</code>, <code>IT</code>, <code>E-Commerce</code>, <code>Telecom</code>, <code>Energy</code>, <code>Other</code></td></tr>
    <tr><td><code>sizeBand</code></td><td>string</td><td>Yes</td><td>Enum: <code>1-10</code>, <code>11-50</code>, <code>51-200</code>, <code>201-500</code>, <code>501-1000</code>, <code>1000+</code></td></tr>
    <tr><td><code>headquartersCity</code></td><td>string</td><td>Yes</td><td>2–60 chars (e.g., Almaty, Astana, Shymkent)</td></tr>
    <tr><td><code>country</code></td><td>string</td><td>Yes</td><td>ISO 3166-1 alpha-2 code (default <code>"KZ"</code>)</td></tr>
    <tr><td><code>website</code>, <code>logoUrl</code></td><td>string</td><td>No</td><td>Valid <code>https://</code> URL (≤ 255 chars)</td></tr>
    <tr><td><code>description</code></td><td>string</td><td>No</td><td>Company overview, max 2,000 chars</td></tr>
    <tr><td><code>verified</code></td><td>bool</td><td>Yes</td><td>Verification flag (default <code>false</code>)</td></tr>
    <tr><td><code>openVacanciesCount</code></td><td>int32</td><td>Yes</td><td>Computed counter ≥ 0 (maintained on Op 9)</td></tr>
    <tr><td><code>contactEmail</code></td><td>string</td><td>Yes</td><td>Valid recruiter email address</td></tr>
    <tr><td><code>createdAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC ISO-8601 timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-cols">{sample_companies}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 8, Op 9 (<code>$inc</code>), Op 10. &nbsp;|&nbsp;
  <strong>Planned Indexes:</strong> <code>&#123; slug: 1 &#125;</code> (unique — Op 8); <code>&#123; industry: 1, headquartersCity: 1 &#125;</code> (directory filter).
</p>
<p class="note">
  <strong>Growth check:</strong> Contains no embedded arrays. All strings are length-capped and <code>openVacanciesCount</code> is a scalar <code>int32</code>.
  Maximum realistic document size is ~3.2 KB (0.02% of 16 MB).
</p>

<h2>3.2 Collection: <code>vacancies</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:24%">Field</th><th style="width:13%">BSON Type</th><th style="width:7%">Req.</th><th style="width:56%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>company</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, name, logoUrl, verified &#125;</code></td></tr>
    <tr><td><code>title</code>, <code>city</code></td><td>string</td><td>Yes</td><td><code>title</code>: 4–120 chars; <code>city</code>: 2–60 chars (or <code>"Remote"</code>)</td></tr>
    <tr><td><code>workMode</code></td><td>string</td><td>Yes</td><td>Enum: <code>onsite</code>, <code>hybrid</code>, <code>remote</code></td></tr>
    <tr><td><code>employmentType</code></td><td>string</td><td>Yes</td><td>Enum: <code>full-time</code>, <code>part-time</code>, <code>contract</code>, <code>internship</code></td></tr>
    <tr><td><code>experienceLevel</code></td><td>string</td><td>Yes</td><td>Enum: <code>intern</code>, <code>junior</code>, <code>middle</code>, <code>senior</code>, <code>lead</code></td></tr>
    <tr><td><code>salary</code></td><td>object</td><td>No</td><td><code>min</code>/<code>max</code> (int32 ≥ 0, <code>max ≥ min</code>), <code>currency</code> (<code>KZT</code>/<code>USD</code>/<code>EUR</code>), <code>period</code>, <code>isGross</code></td></tr>
    <tr><td><code>skills</code></td><td>array&lt;string&gt;</td><td>Yes</td><td>1–20 normalized skill tags (each ≤ 40 chars)</td></tr>
    <tr><td><code>description</code></td><td>string</td><td>Yes</td><td>Role summary, max 5,000 chars</td></tr>
    <tr><td><code>requirements</code></td><td>array&lt;string&gt;</td><td>No</td><td>0–15 bullet items (each ≤ 200 chars)</td></tr>
    <tr><td><code>status</code></td><td>string</td><td>Yes</td><td>Enum: <code>draft</code>, <code>active</code>, <code>paused</code>, <code>closed</code></td></tr>
    <tr><td><code>stats</code></td><td>object</td><td>Yes</td><td>Computed: <code>applicationsCount</code> (int32 ≥ 0), <code>viewsCount</code> (int32 ≥ 0)</td></tr>
    <tr><td><code>publishedAt</code>, <code>expiresAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps (<code>expiresAt &gt; publishedAt</code>)</td></tr>
  </tbody>
</table>
<pre class="sample-cols">{sample_vacancies}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 1, Op 2, Op 3 (<code>$inc</code>), Op 8, Op 9. &nbsp;|&nbsp;
  <strong>Planned Indexes:</strong> <code>&#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125;</code> (Op 1);
  <code>&#123; status: 1, skills: 1, "salary.min": 1 &#125;</code> (Op 1 multikey);
  <code>&#123; "company._id": 1, status: 1, publishedAt: -1 &#125;</code> (Op 8, Op 10).
</p>
<p class="note">
  <strong>Growth check:</strong> Only two bounded arrays: <code>skills[]</code> (max 20, ~0.5 KB) and <code>requirements[]</code> (max 15, ~3 KB).
  Neither grows with usage; applications and bookmarks live outside. Maximum realistic document size is ~10 KB (0.06% of 16 MB).
</p>

<!-- ==================== PAGE 6: STEP 3 (CANDIDATES + INDEX SUMMARY) ==================== -->
<div class="section-break"></div>
<h2>3.3 Collection: <code>candidates</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:23%">Field</th><th style="width:15%">BSON Type</th><th style="width:7%">Req.</th><th style="width:55%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>fullName</code>, <code>city</code></td><td>string</td><td>Yes</td><td><code>fullName</code>: 2–100 chars; <code>city</code>: 2–60 chars</td></tr>
    <tr><td><code>email</code></td><td>string</td><td>Yes</td><td>Unique, lowercase valid email address</td></tr>
    <tr><td><code>phone</code></td><td>string</td><td>No</td><td>E.164 format (e.g., <code>+77015551234</code>)</td></tr>
    <tr><td><code>headline</code>, <code>summary</code></td><td>string</td><td>No</td><td><code>headline</code> ≤ 120 chars; <code>summary</code> ≤ 2,000 chars</td></tr>
    <tr><td><code>expectedSalary</code></td><td>object</td><td>No</td><td><code>min</code> (int32 ≥ 0), <code>currency</code> (<code>KZT</code>/<code>USD</code>/<code>EUR</code>)</td></tr>
    <tr><td><code>skills</code></td><td>array&lt;string&gt;</td><td>Yes</td><td>0–30 skill tags (each ≤ 40 chars)</td></tr>
    <tr><td><code>experience</code></td><td>array&lt;object&gt;</td><td>No</td><td>0–20 items: <code>&#123; companyName, role, startYear, endYear|null, isCurrent &#125;</code></td></tr>
    <tr><td><code>education</code></td><td>array&lt;object&gt;</td><td>No</td><td>0–10 items: <code>&#123; institution, degree, graduationYear &#125;</code></td></tr>
    <tr><td><code>resumeUrl</code></td><td>string</td><td>No</td><td>HTTPS URL to latest PDF resume</td></tr>
    <tr><td><code>savedVacancyIds</code></td><td>array&lt;ObjectId&gt;</td><td>Yes</td><td>M:N reference list of bookmarked vacancies; hard cap ≤ 100</td></tr>
    <tr><td><code>openToWork</code></td><td>bool</td><td>Yes</td><td>Visibility toggle (default <code>true</code>)</td></tr>
    <tr><td><code>createdAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-cols">{sample_candidates}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 7 (bookmark toggle), profile edits. &nbsp;|&nbsp;
  <strong>Planned Indexes:</strong> <code>&#123; email: 1 &#125;</code> (unique lookup); <code>&#123; openToWork: 1, city: 1, skills: 1 &#125;</code> (talent filter).
</p>
<p class="note">
  <strong>Growth check:</strong> Every array is capped in application validation: <code>skills[]</code> ≤ 30 (~0.8 KB),
  <code>experience[]</code> ≤ 20 (~3 KB), <code>education[]</code> ≤ 10 (~1.2 KB), and <code>savedVacancyIds[]</code> ≤ 100 ObjectIds
  (100 × 12 bytes = 1.2 KB). Exceeding 100 bookmarks prompts eviction or extraction to a <code>saved_vacancies</code> collection.
  Worst-case size is ~9 KB (0.06% of 16 MB). Storing ObjectIds rather than vacancy snapshots avoids bloating candidates by 300+ KB and prevents stale salary/status data.
</p>

<h2>3.4 Collection Index Coverage Check (Cross-Reference to Step 1)</h2>
<p>Every planned index serves at least one ranked operation from Step 1; no speculative indexes are defined.</p>
<table class="compact">
  <thead>
    <tr><th style="width:16%">Collection</th><th style="width:44%">Planned Index Key Pattern</th><th style="width:15%">Type</th><th style="width:25%">Step 1 Operation(s)</th></tr>
  </thead>
  <tbody>
    <tr><td><code>companies</code></td><td><code>&#123; slug: 1 &#125;</code></td><td>Unique</td><td>Op 8 (company profile URL)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125;</code></td><td>Compound (ESR)</td><td>Op 1 (search feed)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; status: 1, skills: 1, "salary.min": 1 &#125;</code></td><td>Multikey</td><td>Op 1 (skill + salary filter)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; "company._id": 1, status: 1, publishedAt: -1 &#125;</code></td><td>Compound</td><td>Op 8 &amp; Op 10 (fan-out)</td></tr>
    <tr><td><code>candidates</code></td><td><code>&#123; email: 1 &#125;</code></td><td>Unique</td><td>Auth / profile lookup (Op 7)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "vacancy._id": 1, "candidate._id": 1 &#125;</code></td><td>Unique</td><td>Op 3 (prevent duplicate)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "vacancy._id": 1, status: 1, appliedAt: -1 &#125;</code></td><td>Compound (ESR)</td><td>Op 4 (recruiter pipeline)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "candidate._id": 1, appliedAt: -1 &#125;</code></td><td>Compound</td><td>Op 5 (candidate dashboard)</td></tr>
  </tbody>
</table>
<p class="meta-line">
  <em>ESR note:</em> In Op 1 and Op 4 compound indexes, Equality fields (<code>status</code>, <code>city</code>, <code>vacancy._id</code>)
  precede Sort fields (<code>publishedAt: -1</code>, <code>appliedAt: -1</code>) and Range fields (<code>salary.min</code>), avoiding in-memory sorts.
</p>

<!-- ==================== PAGE 7: STEP 3 (APPLICATIONS) ==================== -->
<div class="section-break"></div>
<h2>3.5 Collection: <code>applications</code> (Unbounded Growth Collection)</h2>
<table class="compact">
  <thead>
    <tr><th style="width:22%">Field</th><th style="width:15%">BSON Type</th><th style="width:7%">Req.</th><th style="width:56%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>vacancy</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, title, city, companyName &#125;</code></td></tr>
    <tr><td><code>candidate</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, fullName, headline, city, skills[≤ 8] &#125;</code></td></tr>
    <tr><td><code>coverLetter</code></td><td>string</td><td>No</td><td>Candidate message, max 2,000 chars</td></tr>
    <tr><td><code>resumeUrl</code></td><td>string</td><td>Yes</td><td>Snapshot URL of resume submitted at apply time</td></tr>
    <tr><td><code>status</code></td><td>string</td><td>Yes</td><td>Enum: <code>submitted</code>, <code>screening</code>, <code>interview</code>, <code>offer</code>, <code>hired</code>, <code>rejected</code>, <code>withdrawn</code></td></tr>
    <tr><td><code>statusHistory</code></td><td>array&lt;object&gt;</td><td>Yes</td><td>1–20 items: <code>&#123; status, changedAt: date, changedBy &#125;</code> (<code>candidate</code>|<code>recruiter</code>|<code>system</code>)</td></tr>
    <tr><td><code>interviews</code></td><td>array&lt;object&gt;</td><td>Yes</td><td>0–10 embedded rounds (typical 0–6): <code>round</code> (1–10), <code>type</code> (<code>hr_screen</code>|<code>technical</code>|<code>system_design</code>|<code>final</code>), <code>interviewerName</code>, <code>scheduledAt</code>, <code>durationMin</code> (15–240), <code>meetingUrl</code>, <code>outcome</code> (<code>pending</code>|<code>passed</code>|<code>failed</code>|<code>no_show</code>|<code>cancelled</code>), <code>feedback</code> (≤ 1,500 chars or null)</td></tr>
    <tr><td><code>appliedAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-cols">{sample_applications}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 3 (submit), Op 4 (recruiter pipeline), Op 5 (candidate dashboard), Op 6 (schedule/update interview + status).
</p>
<p class="meta-line">
  <strong>Planned Indexes:</strong>
  <code>&#123; "vacancy._id": 1, "candidate._id": 1 &#125;</code> (unique — Op 3);
  <code>&#123; "vacancy._id": 1, status: 1, appliedAt: -1 &#125;</code> (Op 4);
  <code>&#123; "candidate._id": 1, appliedAt: -1 &#125;</code> (Op 5).
</p>
<div class="note">
  <strong>Growth check:</strong> While the <em>collection</em> grows without limit (300k → 1.35M docs/year), each <em>document</em> stays strictly bounded:
  <ul>
    <li><code>interviews[]</code>: typical 0–6 rounds, hard cap 10 (~17 KB absolute worst case with 1,500-char feedback per round; avg &lt; 1 KB).</li>
    <li><code>statusHistory[]</code>: finite 7-state workflow, hard cap 20 entries (~1.4 KB max); overflow events go to <code>application_audit_log</code>.</li>
    <li><code>candidate.skills[]</code>: truncated to top 8 relevant skills inside the Extended Reference (~0.2 KB).</li>
  </ul>
  Worst-case document size stays below 22 KB (avg ~2.6 KB), which is 0.14% of the 16 MB MongoDB limit.
</div>

<!-- ==================== PAGE 8: STEP 4 (DESIGN PATTERNS) ==================== -->
<div class="section-break"></div>
<h1>Step 4. Apply Schema Design Patterns</h1>
<p>
  Two MongoDB schema design patterns address bottlenecks found in Step 1. Each shows the document before and after,
  identifies the Step 1 operations it improves, and states the trade-off accepted.
</p>

<h2>4.1 Extended Reference Pattern</h2>
<p>
  <strong>Problem:</strong> Op 1 (120/s) and Op 2 (180/s) display company name, logo, and verified badge on every vacancy.
  Op 4 (40/s) shows candidate summaries on applicant rows, and Op 5 (35/s) shows vacancy/company summaries in “My Applications”.
  With plain ObjectId references, every call would require a cross-collection <code>$lookup</code>.
</p>

<div class="two-col">
  <div>
    <p class="col-label">Before — Plain Reference (requires <code>$lookup</code>)</p>
<pre>// vacancies document
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "companyId": ObjectId("673a1e104b8e2c001a9c0001"),
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "city": "Almaty",
  "status": "active"
}}

// applications document
{{
  "_id": ObjectId("673a21004b8e2c001a9c3001"),
  "vacancyId": ObjectId("673a1f004b8e2c001a9c1001"),
  "candidateId": ObjectId("673a20104b8e2c001a9c2001"),
  "status": "interview"
}}</pre>
  </div>
  <div>
    <p class="col-label">After — Extended Reference (single-doc read)</p>
<pre>// vacancies document
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "company": {{
    "_id": ObjectId("673a1e104b8e2c001a9c0001"),
    "name": "SteppePay Technologies",
    "logoUrl": "https://cdn.workbridge.kz/logos/steppepay-technologies.png",
    "verified": true
  }},
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "city": "Almaty",
  "status": "active"
}}

// applications document
{{
  "_id": ObjectId("673a21004b8e2c001a9c3001"),
  "vacancy": {{
    "_id": ObjectId("673a1f004b8e2c001a9c1001"),
    "title": "Senior Backend Engineer (Go / MongoDB)",
    "city": "Almaty", "companyName": "SteppePay Technologies"
  }},
  "candidate": {{
    "_id": ObjectId("673a20104b8e2c001a9c2001"),
    "fullName": "Amina Nurlanova", "city": "Almaty",
    "headline": "Senior Go &amp; Distributed Systems Engineer",
    "skills": ["Go", "MongoDB", "Docker", "Kafka"]
  }},
  "status": "interview"
}}</pre>
  </div>
</div>

<ul>
  <li><strong>Operations improved:</strong> Op 1 (120/s), Op 2 (180/s), Op 4 (40/s), and Op 5 (35/s) — ~375 peak reads/s become zero-<code>$lookup</code> single-collection queries.</li>
  <li><strong>Cost accepted:</strong> Duplicated fields and fan-out updates. When a company renames itself or updates its logo (Op 10, 30/day), a background job runs <code>updateMany</code> across <code>vacancies</code> (10–18 docs per company on average) and open <code>applications</code>. Brief staleness (seconds) is acceptable. Historical closed applications keep their snapshot when a candidate edits their headline.</li>
</ul>

<h2>4.2 Computed Pattern</h2>
<p>
  <strong>Problem:</strong> Every vacancy page view (Op 2, 180/s) displays the applicant count, and every company profile view
  (Op 8, 15/s) displays the number of active open roles. Running <code>countDocuments()</code> across 1.35M applications
  180 times per second causes unnecessary index scans and CPU load.
</p>

<div class="two-col">
  <div>
    <p class="col-label">Before — Count on Every Read</p>
<pre>// vacancies document (no stored counter)
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "status": "active"
}}
// Extra query on every Op 2:
db.applications.countDocuments({{
  "vacancy._id": ObjectId("673a1f004b8e2c001a9c1001")
}});

// Extra query on every Op 8:
db.vacancies.countDocuments({{
  "company._id": ObjectId("673a1e104b8e2c001a9c0001"),
  "status": "active"
}});</pre>
  </div>
  <div>
    <p class="col-label">After — Precomputed Counters (O(1) read)</p>
<pre>// vacancies document
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "status": "active",
  "stats": {{
    "applicationsCount": 42,
    "viewsCount": 1180
  }}
}}

// companies document
{{
  "_id": ObjectId("673a1e104b8e2c001a9c0001"),
  "name": "SteppePay Technologies",
  "openVacanciesCount": 14
}}</pre>
  </div>
</div>

<ul>
  <li><strong>Operations improved:</strong> Op 2 (180/s) drops from 2 queries to 1 single-document read; Op 8 (15/s) reads <code>openVacanciesCount</code> directly from <code>companies</code>.</li>
  <li><strong>Cost accepted:</strong> One extra atomic <code>$inc</code> write per new application (Op 3, 15/s) and per vacancy status change (Op 9, 400/day). Without a multi-document transaction, a crash between <code>insertOne</code> and <code>$inc</code> can leave ±1 drift, mitigated cheaply by a nightly reconciliation job.</li>
</ul>

<p class="note">
  <strong>Patterns deliberately not applied:</strong> <em>Bucket</em> is unnecessary because there is no high-frequency time-series event stream.
  <em>Outlier</em> is unnecessary because <code>savedVacancyIds</code> is capped at 100 and <code>interviews</code> at 10.
  <em>Subset</em> can be added later if company bios or recruiter notes grow significantly, but today vacancies average ~3.5 KB.
</p>

<!-- ==================== PAGE 9: STEP 5 (QUERIES) ==================== -->
<div class="section-break"></div>
<h1>Step 5. Evaluate the Model</h1>

<h2>5.1 Queries for the Three Most Important Operations</h2>
<p>
  All queries use valid <code>mongosh</code> syntax and match the exact field names, nesting, and <code>ObjectId</code>s from
  <code>data/samples/*.json</code>. None of the top three operations requires a <code>$lookup</code>.
</p>

<h3>Operation 1 — Search &amp; filter active vacancies (Read · 120/s peak · &lt; 50 ms)</h3>
<pre class="query">// Single-collection read, 0 $lookup.
// Uses &#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125; or multikey skills index.
db.vacancies.find(
  &#123;
    status: "active",
    city: "Almaty",
    workMode: &#123; $in: ["hybrid", "remote"] &#125;,
    skills: &#123; $all: ["Go", "MongoDB"] &#125;,
    "salary.min": &#123; $gte: 1000000 &#125;
  &#125;,
  &#123;
    title: 1,
    city: 1,
    workMode: 1,
    salary: 1,
    skills: 1,
    "company._id": 1,
    "company.name": 1,
    "company.logoUrl": 1,
    "company.verified": 1,
    "stats.applicationsCount": 1,
    publishedAt: 1
  &#125;
).sort(&#123; publishedAt: -1 &#125;).limit(20);</pre>

<h3>Operation 2 — View a single vacancy page (Read · 180/s peak · &lt; 40 ms)</h3>
<pre class="query">// Single-document primary-key lookup, 0 $lookup.
// Extended Reference provides company summary; Computed pattern provides applicant count.
db.vacancies.findOne(
  &#123; _id: ObjectId("673a1f004b8e2c001a9c1001") &#125;,
  &#123;
    title: 1, city: 1, workMode: 1, employmentType: 1, experienceLevel: 1,
    salary: 1, skills: 1, description: 1, requirements: 1,
    company: 1, stats: 1, status: 1, publishedAt: 1, expiresAt: 1
  &#125;
);</pre>

<h3>Operation 3 — Submit a new job application (Write · 15/s peak · Durable <code>w: "majority"</code>)</h3>
<pre class="query">// Step A: Insert durable application (unique index &#123; "vacancy._id": 1, "candidate._id": 1 &#125; blocks duplicates)
db.applications.insertOne(
  &#123;
    _id: ObjectId("673a21004b8e2c001a9c3002"),
    vacancy: &#123;
      _id: ObjectId("673a1f004b8e2c001a9c1001"),
      title: "Senior Backend Engineer (Go / MongoDB)",
      city: "Almaty",
      companyName: "SteppePay Technologies"
    &#125;,
    candidate: &#123;
      _id: ObjectId("673a20104b8e2c001a9c2001"),
      fullName: "Amina Nurlanova",
      headline: "Senior Go &amp; Distributed Systems Engineer",
      city: "Almaty",
      skills: ["Go", "MongoDB", "Docker", "Kafka"]
    &#125;,
    coverLetter: "Excited to contribute to SteppePay's high-throughput Go payment services.",
    resumeUrl: "https://cdn.workbridge.kz/resumes/amina-nurlanova-2026.pdf",
    status: "submitted",
    statusHistory: [
      &#123; status: "submitted", changedAt: new Date("2026-12-27T13:30:00Z"), changedBy: "candidate" &#125;
    ],
    interviews: [],
    appliedAt: new Date("2026-12-27T13:30:00Z"),
    updatedAt: new Date("2026-12-27T13:30:00Z")
  &#125;,
  &#123; writeConcern: &#123; w: "majority" &#125; &#125;
);

// Step B: Increment Computed counter (wrap in a transaction if zero drift is required)
db.vacancies.updateOne(
  &#123; _id: ObjectId("673a1f004b8e2c001a9c1001") &#125;,
  &#123; $inc: &#123; "stats.applicationsCount": 1 &#125; &#125;,
  &#123; writeConcern: &#123; w: "majority" &#125; &#125;
);</pre>

<p class="note">
  <strong>Additional check — Operation 6 (atomic interview scheduling):</strong>
  Because <code>interviews[]</code> is embedded, adding a round and updating <code>status</code> executes as one atomic write:
  <code>db.applications.updateOne(&#123; _id: ObjectId("673a21004b8e2c001a9c3001") &#125;, &#123; $push: &#123; interviews: newRound, statusHistory: evt &#125;, $set: &#123; status: "interview", updatedAt: now &#125; &#125;)</code>.
</p>

<!-- ==================== PAGE 10: CRITICAL EVALUATION ==================== -->
<div class="section-break"></div>
<h2>5.2 Comparison with a Relational Design (SQL)</h2>
<p>
  In a normalized 3NF relational schema (PostgreSQL/MySQL), the same WorkBridge domain requires <strong>9 tables</strong>:
  <code>companies</code>, <code>vacancies</code>, <code>vacancy_skills</code>, <code>candidates</code>, <code>candidate_experience</code>,
  <code>candidate_education</code>, <code>saved_vacancies</code> (M:N join table), <code>applications</code> (plus <code>status_history</code>),
  and <code>interviews</code>. The MongoDB CRD consolidates these into <strong>4 collections</strong>.
</p>

<table>
  <thead>
    <tr>
      <th style="width:20%">Dimension</th>
      <th style="width:40%">Relational (3NF, 9 Tables)</th>
      <th style="width:40%">WorkBridge MongoDB (4 Collections)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Op 1 &amp; Op 2</strong><br>(Hot Vacancy Reads)</td>
      <td><code>JOIN companies</code> + <code>JOIN vacancy_skills</code> + <code>COUNT(applications)</code> on every request.</td>
      <td>Single-collection query (0 <code>$lookup</code>); company badge &amp; applicant count live inside <code>vacancies</code>.</td>
    </tr>
    <tr>
      <td><strong>Op 4 &amp; Op 5</strong><br>(Pipelines / Dashboards)</td>
      <td>Multi-table <code>JOIN</code> across <code>applications</code>, <code>candidates</code>, <code>vacancies</code>, <code>companies</code>, and <code>interviews</code>.</td>
      <td>Single-collection query using Extended References and embedded <code>interviews[]</code>.</td>
    </tr>
    <tr>
      <td><strong>Op 6</strong><br>(Schedule Interview)</td>
      <td>Transaction spanning <code>interviews</code> + <code>applications</code> + <code>status_history</code>.</td>
      <td>Single-document atomic update (no multi-doc transaction required).</td>
    </tr>
    <tr>
      <td><strong>Op 10</strong><br>(Rename Company)</td>
      <td>Updates 1 row in <code>companies</code>; immediately reflected everywhere.</td>
      <td>Fan-out <code>updateMany</code> on <code>vacancies</code> and active <code>applications</code>; brief eventual consistency.</td>
    </tr>
    <tr>
      <td><strong>Ad-hoc Analytics</strong></td>
      <td>Strong (e.g., avg interviews by interviewer across all companies).</td>
      <td>Harder — requires <code>$unwind: "$interviews"</code> across 1.35M docs.</td>
    </tr>
    <tr>
      <td><strong>Integrity Constraints</strong></td>
      <td>Native foreign keys &amp; cascading updates enforced by DBMS.</td>
      <td>No native FKs; enforced by app logic, JSON Schema validation, and reconciliation.</td>
    </tr>
  </tbody>
</table>

<h2>5.3 Advantages Gained vs. Costs Accepted</h2>
<div class="two-col">
  <div>
    <p class="col-label">Advantages Gained</p>
    <ul style="font-size:7.9pt;">
      <li><strong>Single-document hot reads:</strong> Top reads (~375/s peak) hit one collection with zero <code>$lookup</code>.</li>
      <li><strong>Atomic business updates:</strong> Adding an interview round, appending history, and changing <code>status</code> happen atomically (Op 6).</li>
      <li><strong>O(1) counters:</strong> Precomputed <code>applicationsCount</code> and <code>openVacanciesCount</code> avoid counting 1.35M rows.</li>
      <li><strong>Bounded document size:</strong> Every embedded array is capped; worst-case size stays &lt; 22 KB (≪ 16 MB).</li>
      <li><strong>Sharding readiness:</strong> <code>applications</code> can later be sharded by <code>vacancy._id</code> if volume grows 100×.</li>
    </ul>
  </div>
  <div>
    <p class="col-label">Costs Accepted</p>
    <ul style="font-size:7.9pt;">
      <li><strong>Duplicated metadata:</strong> Company name/logo/verified and candidate headline/skills are copied in Extended References.</li>
      <li><strong>Update fan-out:</strong> Op 10 (company rename) requires async <code>updateMany</code> across <code>vacancies</code> and <code>applications</code>.</li>
      <li><strong>Eventual consistency:</strong> Brief lag on renamed company logos and possible ±1 counter drift without transactions.</li>
      <li><strong>Manual referential integrity:</strong> Application code must verify IDs exist and handle archived vacancies cleanly.</li>
      <li><strong>Cross-company interview queries:</strong> Listing upcoming interviews per interviewer needs <code>$unwind</code> or a dedicated projection.</li>
    </ul>
  </div>
</div>

<h2>5.4 Chosen Approach</h2>
<p>
  Among the three modeling postures from Yulia Genkina’s talk — <em>the simpler model</em> (mostly references),
  <em>a bit of both</em> (selective embedding, targeted references, and light patterns), and
  <em>the most performant model</em> (heavy denormalization and pre-materialized views) — WorkBridge uses
  <strong>“a bit of both”</strong>.
</p>
<p>
  At ~4.5 GB after one year and ~375 peak reads/s, WorkBridge does not need the write complexity of extreme denormalization.
  At the same time, a purely normalized 5-collection model would force <code>$lookup</code> joins and <code>countDocuments()</code>
  scans on every search card and vacancy page view (Ops 1 and 2). Combining 4 core collections with bounded embedded arrays
  (<code>interviews[]</code>, <code>savedVacancyIds[]</code>), targeted Extended References, and two Computed counters balances
  read latency, atomic updates, and maintainable consistency.
</p>

<h2>5.5 Adaptation to Changed Assumptions</h2>
<ul style="font-size:8pt;">
  <li><strong>If a company posts 10,000+ vacancies (instead of 200):</strong> Because <code>vacancies</code> is a separate collection, no unbounded array breaks. However, Op 10 fan-out grows to 10,000 docs, so we would batch updates or drop non-essential copied fields (e.g., store only <code>company._id</code> + CDN-cached logo URLs).</li>
  <li><strong>If candidates save 100,000 vacancies (instead of ≤ 100):</strong> <code>savedVacancyIds[]</code> would reach ~1.2 MB and slow profile reads. We would extract a <code>saved_vacancies</code> collection (<code>&#123; candidateId, vacancyId, savedAt &#125;</code>) with a unique compound index.</li>
  <li><strong>If interviewers need a global calendar read at 100 req/s:</strong> We would extract <code>interviews</code> back into its own collection (or maintain a schedule projection) indexed by <code>&#123; interviewerName: 1, scheduledAt: 1 &#125;</code>, avoiding <code>$unwind</code> on 1.35M applications.</li>
</ul>

<p class="meta-line" style="margin-top:22px; padding-top:8px; border-top:0.5px solid #aaaaaa; text-align:center; color:#555555;">
  WorkBridge Job Portal (Topic #11) · Diagrams: <code>docs/a3/erd.(svg|png|drawio)</code>, <code>docs/a3/crd.(svg|png|drawio)</code> · Samples: <code>data/samples/*.json</code>
</p>

</body>
</html>
"""

out = DOCS / "report.html"
out.write_text(html, encoding="utf-8")
print(f"Wrote {out} ({len(html):,} bytes)")
