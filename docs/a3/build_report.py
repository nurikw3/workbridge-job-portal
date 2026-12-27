#!/usr/bin/env python3
"""Build docs/a3/report.html with inline SVGs and validated sample JSONs."""
from html import escape
from pathlib import Path

ROOT = Path("/Users/nurasyk/.gemini/antigravity/scratch/job-portal-a3")
DOCS = ROOT / "docs" / "a3"
SAMPLES = ROOT / "data" / "samples"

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
    margin: 9.5mm 12mm 11mm 12mm;
    @bottom-left {{
      content: "Assignment 3 · Data Modeling — WorkBridge Job Portal (Topic #11)";
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 7pt;
      color: #64748b;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
      font-size: 7pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    margin: 0;
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 8.1pt;
    line-height: 1.3;
    color: #1e293b;
    margin: 0;
    padding: 0;
  }}

  /* Title Page */
  .title-page {{
    width: 210mm;
    height: 297mm;
    padding: 28mm 22mm 24mm 22mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: linear-gradient(180deg, #0f172a 0%, #0f172a 50mm, #ffffff 50mm, #ffffff 100%);
    page-break-after: always;
  }}
  .tp-brand {{
    color: #ffffff;
  }}
  .tp-kicker {{
    font-size: 9pt;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #5eead4;
    font-weight: 700;
    margin-bottom: 6px;
  }}
  .tp-uni {{
    font-size: 13pt;
    font-weight: 600;
    color: #e2e8f0;
  }}
  .tp-center {{
    margin-top: 22mm;
  }}
  .tp-tag {{
    display: inline-block;
    background: #f0fdfa;
    color: #0f766e;
    border: 1px solid #99f6e4;
    font-size: 9pt;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 14px;
  }}
  .tp-title {{
    font-size: 27pt;
    line-height: 1.15;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 12px 0;
  }}
  .tp-subtitle {{
    font-size: 13pt;
    color: #475569;
    line-height: 1.45;
    margin: 0 0 22px 0;
    max-width: 155mm;
  }}
  .tp-metrics {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin-top: 16px;
  }}
  .tp-metric {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-top: 3px solid #0f766e;
    border-radius: 6px;
    padding: 10px 12px;
  }}
  .tp-metric strong {{
    display: block;
    font-size: 14pt;
    color: #0f172a;
  }}
  .tp-metric span {{
    font-size: 8pt;
    color: #475569;
  }}
  .tp-meta {{
    border-top: 1.5px solid #cbd5e1;
    padding-top: 14px;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px 24px;
    font-size: 9.2pt;
  }}
  .tp-meta div strong {{
    display: block;
    font-size: 7.5pt;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748b;
    margin-bottom: 2px;
  }}
  .tp-placeholder {{
    color: #0f766e;
    font-weight: 600;
  }}

  /* Headings */
  h1 {{
    font-size: 13pt;
    font-weight: 800;
    color: #0f172a;
    border-bottom: 2px solid #0f766e;
    padding-bottom: 2px;
    margin: 0 0 6px 0;
    page-break-after: avoid;
  }}
  h1 .step-pill {{
    display: inline-block;
    background: #0f766e;
    color: #ffffff;
    font-size: 7.3pt;
    font-weight: 700;
    padding: 1.5px 6px;
    border-radius: 4px;
    vertical-align: 1.5px;
    margin-right: 6px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }}
  h2 {{
    font-size: 9.8pt;
    font-weight: 700;
    color: #0f172a;
    margin: 7px 0 3px 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 8.7pt;
    font-weight: 700;
    color: #0f766e;
    margin: 6px 0 2px 0;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 4px 0;
    text-align: left;
  }}
  ul {{
    margin: 1.5px 0 4px 0;
    padding-left: 15px;
  }}
  li {{
    margin-bottom: 1.5px;
  }}
  code {{
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 7.2pt;
    background: #f1f5f9;
    padding: 0.5px 2.5px;
    border-radius: 3px;
    color: #0f172a;
  }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 3px 0 5px 0;
    font-size: 7.3pt;
    line-height: 1.24;
  }}
  th {{
    background: #0f172a;
    color: #f8fafc;
    font-weight: 700;
    text-align: left;
    padding: 3px 5px;
    border: 1px solid #0f172a;
  }}
  td {{
    padding: 2.5px 5px;
    border: 1px solid #cbd5e1;
    vertical-align: top;
  }}
  tbody tr:nth-child(even) td {{
    background: #f8fafc;
  }}
  table.compact td, table.compact th {{
    padding: 2px 4.5px;
    font-size: 6.9pt;
    line-height: 1.2;
  }}

  /* Badges */
  .badge {{
    display: inline-block;
    font-size: 6.8pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    text-transform: uppercase;
  }}
  .badge-read {{ background: #e0f2fe; color: #075985; }}
  .badge-write {{ background: #fef3c7; color: #92400e; }}
  .badge-emb {{ background: #ccfbf1; color: #115e59; }}
  .badge-ref {{ background: #e2e8f0; color: #1e293b; }}

  /* Code Blocks */
  pre {{
    font-family: "SF Mono", Menlo, Consolas, monospace;
    font-size: 5.95pt;
    line-height: 1.18;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3px solid #0f766e;
    border-radius: 4px;
    padding: 4px 6px;
    margin: 2.5px 0 4px 0;
    white-space: pre-wrap;
    word-break: break-word;
    color: #0f172a;
    page-break-inside: avoid;
  }}
  pre.query {{
    font-size: 6.45pt;
    line-height: 1.24;
    background: #0f172a;
    color: #e2e8f0;
    border: none;
    border-left: 3px solid #2dd4bf;
    padding: 5px 8px;
  }}
  pre.before {{
    border-left-color: #ef4444;
    background: #fef2f2;
  }}
  pre.after {{
    border-left-color: #10b981;
    background: #ecfdf5;
  }}

  /* Callouts & Cards */
  .callout {{
    background: #f0fdfa;
    border: 1px solid #99f6e4;
    border-left: 3px solid #0f766e;
    border-radius: 4px;
    padding: 4px 7px;
    margin: 3px 0 5px 0;
    font-size: 7.3pt;
    line-height: 1.25;
    page-break-inside: avoid;
  }}
  .callout.warn {{
    background: #fffbeb;
    border-color: #fcd34d;
    border-left-color: #d97706;
  }}
  .callout.neutral {{
    background: #f8fafc;
    border-color: #cbd5e1;
    border-left-color: #334155;
  }}
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
    margin: 2px 0 4px 0;
  }}
  .col-card {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 5px;
    padding: 4px 6px;
    font-size: 7.2pt;
    page-break-inside: avoid;
  }}
  .col-card strong.hdr {{
    display: block;
    font-size: 7.6pt;
    color: #0f172a;
    margin-bottom: 2px;
  }}
  .rel-card {{
    border: 1px solid #e2e8f0;
    border-left: 3px solid #334155;
    border-radius: 4px;
    padding: 3.5px 7px;
    margin-bottom: 3.8px;
    background: #ffffff;
    font-size: 7.3pt;
    line-height: 1.24;
    page-break-inside: avoid;
  }}
  .rel-card p {{ margin: 0; }}
  .rel-card.embed {{
    border-left-color: #0f766e;
  }}
  .rel-card .rel-head {{
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 1.5px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  /* Diagrams */
  .diagram-wrap {{
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 3px;
    margin: 3px 0 4px 0;
    background: #ffffff;
    page-break-inside: avoid;
  }}
  .diagram-wrap svg {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .caption {{
    font-size: 6.9pt;
    color: #475569;
    text-align: center;
    margin-top: 1.5px;
    font-style: italic;
  }}

  .section-break {{
    page-break-before: always;
  }}
  .avoid-break {{
    page-break-inside: avoid;
  }}
  .growth-box {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 4px;
    padding: 3px 6px;
    font-size: 7pt;
    line-height: 1.22;
    margin-top: 2px;
    page-break-inside: avoid;
  }}
  .meta-line {{
    font-size: 6.95pt;
    color: #334155;
    margin: 1.5px 0 2.5px 0;
  }}
  pre.sample-tight {{
    font-size: 5.55pt;
    line-height: 1.15;
    padding: 3px 5px;
    margin: 2px 0 3px 0;
  }}
</style>
</head>
<body>

<!-- ==================== TITLE PAGE ==================== -->
<div class="title-page">
  <div class="tp-brand">
    <div class="tp-kicker">Astana IT University · Advanced Databases (NoSQL)</div>
    <div class="tp-uni">Assignment 3 · Data Modeling — How to Think in Documents</div>
  </div>

  <div class="tp-center">
    <div class="tp-tag">Topic #11 · Job Portal</div>
    <h1 class="tp-title" style="border:none; padding:0; margin:0 0 12px 0;">WorkBridge Job Portal:<br>MongoDB Document Data Model</h1>
    <p class="tp-subtitle">
      A workload-driven schema design following MongoDB’s five-step methodology:
      from ranked application operations and conceptual ERD to finalized collections,
      schema design patterns, query verification, and critical trade-off analysis.
    </p>
    <div class="tp-metrics">
      <div class="tp-metric"><strong>5 → 4</strong><span>ERD Entities → Collections</span></div>
      <div class="tp-metric"><strong>10</strong><span>Ranked Operations</span></div>
      <div class="tp-metric"><strong>2</strong><span>Applied Design Patterns</span></div>
      <div class="tp-metric"><strong>1.35M</strong><span>Year-1 Applications</span></div>
    </div>
  </div>

  <div class="tp-meta">
    <div><strong>Student Name</strong><span>Nurassyl Beisenbek</span></div>
    <div><strong>Academic Group</strong><span>BDA-2508</span></div>
    <div><strong>Course / Term</strong>Advanced Databases (NoSQL) · 1st Attestation (Week 4)</div>
    <div><strong>Instructor</strong><span>Sakhipov Aivar</span></div>
    <div><strong>GitHub Repository</strong><span>https://github.com/nurikw3/workbridge-job-portal</span></div>
    <div><strong>Submission Date</strong>December 27, 2026</div>
  </div>
</div>

<!-- ==================== CONTENT PAGE 1: STEP 1 ==================== -->
<h1><span class="step-pill">Step 1</span> Evaluate the Application Workload</h1>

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
      <th style="width:14%">Entity</th>
      <th style="width:13%">Docs Today</th>
      <th style="width:13%">Docs (Year 1)</th>
      <th style="width:10%">Avg Size</th>
      <th style="width:14%">Total (Today → Y1)</th>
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
      <td><strong>Application</strong><br><span style="font-size:6.6pt;color:#b45309">(unbounded)</span></td>
      <td>300,000</td>
      <td>1,350,000</td>
      <td>~2.6 KB</td>
      <td>780 MB → 3.51 GB</td>
      <td>~25 applications/vacancy today; ~30/vacancy across 45,000 roles in Year 1. Grows continuously without limit.</td>
    </tr>
    <tr>
      <td><strong>Interview</strong><br><span style="font-size:6.6pt;color:#0f766e">(embedded*)</span></td>
      <td>~100,000</td>
      <td>~450,000</td>
      <td>~0.45 KB<br>(subdoc)</td>
      <td>Included in<br><code>applications</code>*</td>
      <td>~20% of applications advance to interviews, averaging 1.5–2 rounds (max 6). *Size counted inside <code>applications</code> avg.</td>
    </tr>
  </tbody>
</table>
<p class="meta-line">
  <strong>Total working data (Year 1):</strong> ~4.51 GB uncompressed (well within a single replica set, easily fitting core hot indexes in RAM).
  <em>Note:</em> <code>applications</code> is the unbounded collection driving long-term storage growth (~1.05M new documents/year).
</p>

<h2>1.3 Ranked Workload Operations (Most → Least Important)</h2>
<p>
  Operations are ranked strictly by business impact and hot-path frequency. Peak rates assume daytime recruiting hours
  (~3×–4× average load). Read latency targets govern which data gets embedded or duplicated in Step 2 and Step 4.
</p>

<table>
  <thead>
    <tr>
      <th style="width:4%">#</th>
      <th style="width:37%">Operation</th>
      <th style="width:8%">Type</th>
      <th style="width:15%">Frequency</th>
      <th style="width:24%">Requirement</th>
      <th style="width:12%">Model Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1</strong></td>
      <td>Search &amp; filter active vacancies by city, work mode, skills, salary range (sorted newest first)</td>
      <td><span class="badge badge-read">Read</span></td>
      <td>120/s peak<br>(~3.5M/day)</td>
      <td>&lt; 50 ms; slight staleness (few sec) acceptable</td>
      <td>Drives <code>vacancies</code> Ext. Ref &amp; compound index</td>
    </tr>
    <tr>
      <td><strong>2</strong></td>
      <td>View a single vacancy page with company summary (name, logo, verified badge) &amp; applicant count</td>
      <td><span class="badge badge-read">Read</span></td>
      <td>180/s peak<br>(~5.0M/day)</td>
      <td>&lt; 40 ms; single-document read, no join</td>
      <td>Drives <code>company</code> Ext. Ref + <code>stats.applicationsCount</code></td>
    </tr>
    <tr>
      <td><strong>3</strong></td>
      <td>Submit a new job application for a vacancy</td>
      <td><span class="badge badge-write">Write</span></td>
      <td>15/s peak<br>(~120k/day)</td>
      <td>Durable (<code>w: "majority"</code>); unique per (vacancy, candidate)</td>
      <td>Separate collection + unique compound index</td>
    </tr>
    <tr>
      <td><strong>4</strong></td>
      <td>Recruiter lists applications for one vacancy filtered by status, showing candidate summary &amp; interviews</td>
      <td><span class="badge badge-read">Read</span></td>
      <td>40/s peak<br>(~300k/day)</td>
      <td>&lt; 100 ms; fresh status &amp; interview schedule</td>
      <td>Drives <code>candidate</code> Ext. Ref + embedded <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>5</strong></td>
      <td>Candidate views “My Applications” dashboard with vacancy/company summary, status &amp; interviews</td>
      <td><span class="badge badge-read">Read</span></td>
      <td>35/s peak<br>(~280k/day)</td>
      <td>&lt; 100 ms; fresh status &amp; upcoming rounds</td>
      <td>Drives <code>vacancy</code> Ext. Ref + embedded <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>6</strong></td>
      <td>Schedule or update an interview round and advance application status</td>
      <td><span class="badge badge-write">Write</span></td>
      <td>5/s peak<br>(~25k/day)</td>
      <td>Durable (<code>w: "majority"</code>); atomic single-doc update</td>
      <td>Strongly favors embedding <code>interviews[]</code></td>
    </tr>
    <tr>
      <td><strong>7</strong></td>
      <td>Candidate bookmarks or unbookmarks (saves) a vacancy</td>
      <td><span class="badge badge-write">Write</span></td>
      <td>20/s peak<br>(~180k/day)</td>
      <td>&lt; 80 ms; atomic <code>$addToSet</code> / <code>$pull</code></td>
      <td>Bounded <code>savedVacancyIds[]</code> in <code>candidates</code></td>
    </tr>
    <tr>
      <td><strong>8</strong></td>
      <td>View a company profile page with open vacancy count and list of active vacancies</td>
      <td><span class="badge badge-read">Read</span></td>
      <td>15/s peak<br>(~100k/day)</td>
      <td>&lt; 100 ms; slight staleness acceptable</td>
      <td>Computed <code>openVacanciesCount</code> + <code>company._id</code> idx</td>
    </tr>
    <tr>
      <td><strong>9</strong></td>
      <td>Recruiter publishes, edits, or closes a vacancy</td>
      <td><span class="badge badge-write">Write</span></td>
      <td>400/day</td>
      <td>Durable (<code>w: "majority"</code>); updates open counter</td>
      <td>Low write rate; safe to maintain counter</td>
    </tr>
    <tr>
      <td><strong>10</strong></td>
      <td>Company updates profile (name, logo URL, verified badge)</td>
      <td><span class="badge badge-write">Write</span></td>
      <td>30/day</td>
      <td>Durable; eventual consistency on copies OK</td>
      <td>Rare write justifies Ext. Ref fan-out</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Workload Insight:</strong> The read-to-write ratio on hot paths exceeds <strong>15:1</strong> (Ops 1, 2, 4, 5 total ~370 reads/s at peak),
  while metadata mutations like renaming a company (Op 10, 30/day) are extremely rare. Therefore, optimizing read locality via
  selective embedding and small Extended References yields dramatic latency wins at minimal write-amplification cost.
</div>

<!-- ==================== CONTENT PAGE 2: STEP 2 (ERD + DECISIONS) ==================== -->
<div class="section-break"></div>
<h1><span class="step-pill">Step 2</span> Map Entities and Relationships</h1>

<h2>2.1 Conceptual Entity–Relationship Diagram (ERD)</h2>
<p>
  The conceptual ERD describes the WorkBridge domain independently of MongoDB. It contains five core entities
  (<code>Company</code>, <code>Vacancy</code>, <code>Candidate</code>, <code>Application</code>, and <code>Interview</code>),
  including one many-to-many relationship (<code>Candidate</code> saves <code>Vacancy</code>) and numeric ranges on every link.
  Editable draw.io source files are stored in <code>docs/a3/erd.drawio</code> and <code>docs/a3/crd.drawio</code>.
</p>

<div class="diagram-wrap">
  {erd_svg}
  <div class="caption">Figure 1. Conceptual Entity–Relationship Diagram (ERD) of WorkBridge Job Portal — 5 entities, 5 relationships with numeric cardinalities.</div>
</div>

<h2>2.2 Relationship-by-Relationship Modeling Decisions</h2>
<p>
  Each relationship is evaluated against the three questions from Yulia Genkina’s MongoDB talk:
  <em>(1) How often is the related data read together with the parent?</em>
  <em>(2) Is the related data queried independently or by its own fields?</em>
  <em>(3) Does the related data change often or independently of the parent?</em>
</p>

<div class="rel-card">
  <div class="rel-head">
    <span>1. Company — Vacancy &nbsp; (1 : N &nbsp;|&nbsp; 0–200 vacancies per company)</span>
    <span class="badge badge-ref">Reference + Extended Reference</span>
  </div>
  <p>
    <strong>Read together?</strong> Yes, very frequently — Op 1 (120/s) and Op 2 (180/s) both display company name, logo, and verified badge beside every vacancy.
    <strong>Queried independently?</strong> Yes — vacancies are searched and filtered on their own fields (city, salary, skills, <code>publishedAt</code>), never only through a company document.
    <strong>Changes independently?</strong> Yes — companies update profiles independently (Op 10, 30/day) and recruiters publish/edit vacancies (Op 9, 400/day).
    <strong>Decision:</strong> <strong>Reference</strong> <code>companies</code> from <code>vacancies</code> and apply the <strong>Extended Reference</strong> pattern
    by storing <code>company: &#123; _id, name, logoUrl, verified &#125;</code> inside each vacancy. Full embedding would create large, frequently rewritten company documents.
  </p>
</div>

<div class="rel-card">
  <div class="rel-head">
    <span>2. Vacancy — Application &nbsp; (1 : N &nbsp;|&nbsp; 0–2,000 applications per vacancy)</span>
    <span class="badge badge-ref">Reference + Ext. Ref + Computed</span>
  </div>
  <p>
    <strong>Read together?</strong> Only as a count on the vacancy page (Op 2, 180/s); individual applications are read on the candidate dashboard (Op 5, 35/s) with the vacancy’s title, city, and company name.
    <strong>Queried independently?</strong> Yes — recruiters filter applications by <code>status</code> and <code>appliedAt</code> (Op 4, 40/s), and candidates list their own applications (Op 5).
    <strong>Changes independently?</strong> Yes — applications arrive continuously (15/s peak) and move through hiring stages independently of vacancy edits.
    <strong>Decision:</strong> Keep <code>applications</code> in its own collection and <strong>reference</strong> <code>vacancies</code> with an <strong>Extended Reference</strong>
    (<code>vacancy: &#123; _id, title, city, companyName &#125;</code>) plus a <strong>Computed</strong> counter (<code>vacancies.stats.applicationsCount</code>) to keep Op 2 a single read.
  </p>
</div>

<div class="rel-card">
  <div class="rel-head">
    <span>3. Candidate — Application &nbsp; (1 : N &nbsp;|&nbsp; 0–300 applications per candidate)</span>
    <span class="badge badge-ref">Reference + Extended Reference</span>
  </div>
  <p>
    <strong>Read together?</strong> Recruiters reviewing a vacancy’s applicants (Op 4, 40/s) need candidate name, headline, city, and core skills on every row, but not the full work history unless they open the profile.
    <strong>Queried independently?</strong> Yes — candidates are updated and looked up independently of any single application, and recruiters query applications by vacancy and status.
    <strong>Changes independently?</strong> Yes — candidates edit skills, phone, or CV independently; historical applications may even keep a snapshot of the <code>resumeUrl</code> submitted at apply time.
    <strong>Decision:</strong> <strong>Reference</strong> <code>candidates</code> from <code>applications</code> and store an <strong>Extended Reference</strong>
    <code>candidate: &#123; _id, fullName, headline, city, skills[≤ 8] &#125;</code> so Op 4 avoids a <code>$lookup</code> across 40+ applicant rows.
  </p>
</div>

<div class="rel-card embed">
  <div class="rel-head">
    <span>4. Application — Interview &nbsp; (1 : N &nbsp;|&nbsp; 0–6 interviews per application, hard cap 10)</span>
    <span class="badge badge-emb">Embed</span>
  </div>
  <p>
    <strong>Read together?</strong> Almost always — both the recruiter pipeline view (Op 4, 40/s) and the candidate dashboard (Op 5, 35/s) show interview rounds, dates, and outcomes directly inside each application card.
    <strong>Queried independently?</strong> Rarely in the core workload; interview updates always target a known application (Op 6, 5/s).
    <strong>Changes independently?</strong> No — scheduling an interview and advancing <code>application.status</code> happen together as one business action.
    <strong>Decision:</strong> <strong>Embed</strong> <code>interviews[]</code> inside <code>applications</code> (capped at 10 rounds). This eliminates the <code>interviews</code> collection, makes Op 4/Op 5 single-collection reads, and lets Op 6 update the round and status <strong>atomically</strong> in one document write.
  </p>
</div>

<div class="rel-card embed">
  <div class="rel-head">
    <span>5. Candidate — Vacancy “saves” &nbsp; (M : N &nbsp;|&nbsp; 0–100 / candidate · 0–5,000 / vacancy)</span>
    <span class="badge badge-emb">Bounded ObjectId Array</span>
  </div>
  <p>
    <strong>Read together?</strong> Saved vacancy IDs are checked alongside the candidate’s session/profile to highlight bookmarked roles and fetch saved jobs (Op 7, 20/s).
    <strong>Queried independently?</strong> Vacancies rarely ask “list all 5,000 users who bookmarked me”; queries start from the candidate.
    <strong>Changes independently?</strong> Bookmarks toggle frequently (<code>$addToSet</code> / <code>$pull</code>) without changing the vacancy’s core fields.
    <strong>Decision:</strong> <strong>Embed an array of referenced ObjectIds</strong> on the bounded side — <code>candidates.savedVacancyIds[]</code>, capped at 100 entries (~1.2 KB max). Putting IDs on <code>vacancies</code> would create unbounded arrays for viral roles.
  </p>
</div>

<!-- ==================== CONTENT PAGE 3: CRD ==================== -->
<div class="section-break"></div>
<h2>2.3 Collection Relationship Diagram (CRD)</h2>
<p>
  Translating the five conceptual entities using the decisions above produces <strong>four MongoDB collections</strong>:
  <code>companies</code>, <code>vacancies</code>, <code>candidates</code>, and <code>applications</code>.
  <code>Interview</code> is folded inside <code>applications.interviews[]</code>. Every arrow runs from the referencing collection
  to the referenced collection; highlighted inner boxes indicate embedded documents, Extended References, and Computed fields.
</p>

<div class="diagram-wrap">
  {crd_svg}
  <div class="caption">Figure 2. MongoDB Collection Relationship Diagram (CRD) — 4 collections, embedded subdocuments, Extended References, and Computed counters.</div>
</div>

<h2>2.4 ERD → CRD Summary Matrix</h2>
<table>
  <thead>
    <tr>
      <th style="width:20%">Conceptual Entity (ERD)</th>
      <th style="width:18%">MongoDB Representation</th>
      <th style="width:18%">Key Relationship Strategy</th>
      <th style="width:44%">Primary Workload Justification (Step 1)</th>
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
      <td>Embedded in <code>applications.interviews[]</code></td>
      <td>1:N embedded array (0–6 typical, cap 10)</td>
      <td>Always read with application (Ops 4 &amp; 5); Op 6 updates round &amp; status atomically in one write.</td>
    </tr>
  </tbody>
</table>

<div class="callout neutral">
  <strong>Why this CRD is not a copy of the ERD:</strong>
  A naive 1:1 relational port would create 5 tables plus a 6th join table (<code>saved_vacancies</code>) and extra child tables for
  <code>skills</code>, <code>experience</code>, <code>education</code>, and <code>status_history</code> (9 tables total — see Step 5.2).
  Instead, WorkBridge merges <code>Interview</code> into <code>applications</code>, keeps M:N bookmarks as a bounded ObjectId array on
  <code>candidates</code>, and denormalizes small read-only summaries via Extended References to eliminate joins on the hottest 370 reads/s.
</div>

<h2>2.5 Consistency &amp; Reference Conventions</h2>
<p>
  Across all sample JSON documents (<code>data/samples/*.json</code>), schemas (Step 3), and queries (Step 5), the same linked entity IDs are used so readers can trace a complete real-world hiring workflow end-to-end:
</p>
<ul style="font-size:7.8pt;">
  <li>Company <strong>SteppePay Technologies</strong>: <code>ObjectId("673a1e104b8e2c001a9c0001")</code></li>
  <li>Vacancy <strong>Senior Backend Engineer (Go / MongoDB)</strong>: <code>ObjectId("673a1f004b8e2c001a9c1001")</code></li>
  <li>Candidate <strong>Amina Nurlanova</strong>: <code>ObjectId("673a20104b8e2c001a9c2001")</code></li>
  <li>Application linking the vacancy and candidate (status <code>"interview"</code>, 2 embedded rounds): <code>ObjectId("673a21004b8e2c001a9c3001")</code></li>
</ul>
<p class="meta-line">
  <em>JSON Format Note:</em> Sample files in <code>data/samples/</code> use strict RFC 8259 MongoDB Extended JSON v2
  (<code>&#123;"$oid": "..."&#125;</code> and <code>&#123;"$date": "..."&#125;</code>) so every file validates cleanly with <code>python3 -m json.tool</code> and imports directly via <code>mongoimport</code>.
</p>

<!-- ==================== CONTENT PAGE 4: STEP 3 (COMPANIES & VACANCIES) ==================== -->
<div class="section-break"></div>
<h1><span class="step-pill">Step 3</span> Finalize Each Collection</h1>
<p>
  Every collection specifies BSON field types, required flags, allowed values/ranges, one realistic valid JSON document,
  planned indexes explicitly tied to Step 1 operations, and a <strong>growth check</strong> verifying the document stays far below MongoDB’s 16 MB BSON limit.
</p>

<h2>3.1 Collection: <code>companies</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:22%">Field</th><th style="width:12%">BSON Type</th><th style="width:8%">Req.</th><th style="width:58%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>name</code></td><td>string</td><td>Yes</td><td>2–120 chars; non-empty company display name</td></tr>
    <tr><td><code>slug</code></td><td>string</td><td>Yes</td><td>Unique URL-safe kebab-case (<code>^[a-z0-9-]+$</code>)</td></tr>
    <tr><td><code>industry</code></td><td>string</td><td>Yes</td><td>Enum: <code>FinTech</code>, <code>IT</code>, <code>E-Commerce</code>, <code>Telecom</code>, <code>Energy</code>, <code>Other</code></td></tr>
    <tr><td><code>sizeBand</code></td><td>string</td><td>Yes</td><td>Enum: <code>1-10</code>, <code>11-50</code>, <code>51-200</code>, <code>201-500</code>, <code>501-1000</code>, <code>1000+</code></td></tr>
    <tr><td><code>headquartersCity</code></td><td>string</td><td>Yes</td><td>2–60 chars (e.g., Almaty, Astana, Shymkent)</td></tr>
    <tr><td><code>country</code></td><td>string</td><td>Yes</td><td>ISO 3166-1 alpha-2 code (default <code>"KZ"</code>)</td></tr>
    <tr><td><code>website</code></td><td>string</td><td>No</td><td>Valid <code>https://</code> URL (≤ 255 chars)</td></tr>
    <tr><td><code>logoUrl</code></td><td>string</td><td>No</td><td>CDN image URL (≤ 255 chars)</td></tr>
    <tr><td><code>description</code></td><td>string</td><td>No</td><td>Company overview, max 2,000 chars</td></tr>
    <tr><td><code>verified</code></td><td>bool</td><td>Yes</td><td>Platform verification flag (default <code>false</code>)</td></tr>
    <tr><td><code>openVacanciesCount</code></td><td>int32</td><td>Yes</td><td>Computed counter ≥ 0 (maintained on Op 9)</td></tr>
    <tr><td><code>contactEmail</code></td><td>string</td><td>Yes</td><td>Valid recruiter email address</td></tr>
    <tr><td><code>createdAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC ISO-8601 timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-tight" style="font-size:5.4pt; line-height:1.13; columns:2; column-gap:12px;">{sample_companies}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 8 (company page), Op 9 (counter <code>$inc</code>), Op 10 (profile update). &nbsp;|&nbsp;
  <strong>Planned Indexes:</strong> <code>&#123; slug: 1 &#125;</code> (unique — Op 8 URL lookup); <code>&#123; industry: 1, headquartersCity: 1 &#125;</code> (optional company directory filter).
</p>
<div class="growth-box">
  <strong>Growth Check — <code>companies</code>:</strong> Contains <strong>no embedded arrays</strong>. All strings have explicit length caps;
  <code>openVacanciesCount</code> is a scalar <code>int32</code>. Maximum realistic document size is <strong>~3.2 KB</strong> (0.02% of 16 MB).
</div>

<h2>3.2 Collection: <code>vacancies</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:24%">Field</th><th style="width:14%">BSON Type</th><th style="width:8%">Req.</th><th style="width:54%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>company</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, name: string, logoUrl: string, verified: bool &#125;</code></td></tr>
    <tr><td><code>title</code></td><td>string</td><td>Yes</td><td>4–120 chars; role title</td></tr>
    <tr><td><code>city</code></td><td>string</td><td>Yes</td><td>2–60 chars (or <code>"Remote"</code>)</td></tr>
    <tr><td><code>workMode</code></td><td>string</td><td>Yes</td><td>Enum: <code>onsite</code>, <code>hybrid</code>, <code>remote</code></td></tr>
    <tr><td><code>employmentType</code></td><td>string</td><td>Yes</td><td>Enum: <code>full-time</code>, <code>part-time</code>, <code>contract</code>, <code>internship</code></td></tr>
    <tr><td><code>experienceLevel</code></td><td>string</td><td>Yes</td><td>Enum: <code>intern</code>, <code>junior</code>, <code>middle</code>, <code>senior</code>, <code>lead</code></td></tr>
    <tr><td><code>salary</code></td><td>object</td><td>No</td><td><code>min</code>/<code>max</code> (int32 ≥ 0, <code>max ≥ min</code>), <code>currency</code> (<code>KZT</code>/<code>USD</code>/<code>EUR</code>), <code>period</code> (<code>monthly</code>/<code>yearly</code>), <code>isGross</code> (bool)</td></tr>
    <tr><td><code>skills</code></td><td>array&lt;string&gt;</td><td>Yes</td><td>1–20 normalized skill tags (each ≤ 40 chars)</td></tr>
    <tr><td><code>description</code></td><td>string</td><td>Yes</td><td>Role summary, max 5,000 chars</td></tr>
    <tr><td><code>requirements</code></td><td>array&lt;string&gt;</td><td>No</td><td>0–15 bullet items (each ≤ 200 chars)</td></tr>
    <tr><td><code>status</code></td><td>string</td><td>Yes</td><td>Enum: <code>draft</code>, <code>active</code>, <code>paused</code>, <code>closed</code></td></tr>
    <tr><td><code>stats</code></td><td>object</td><td>Yes</td><td>Computed: <code>applicationsCount</code> (int32 ≥ 0), <code>viewsCount</code> (int32 ≥ 0)</td></tr>
    <tr><td><code>publishedAt</code>, <code>expiresAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps (<code>expiresAt &gt; publishedAt</code>)</td></tr>
  </tbody>
</table>
<pre class="sample-tight" style="font-size:5.15pt; line-height:1.1; columns:2; column-gap:12px;">{sample_vacancies}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 1 (search/filter), Op 2 (detail page), Op 3 (<code>stats.applicationsCount</code> <code>$inc</code>), Op 8 (company’s active vacancies), Op 9 (publish/edit).
</p>
<p class="meta-line">
  <strong>Planned Indexes:</strong>
  <code>&#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125;</code> (Op 1 search &amp; sort);
  <code>&#123; status: 1, skills: 1, "salary.min": 1 &#125;</code> (Op 1 multikey skill + salary filter);
  <code>&#123; "company._id": 1, status: 1, publishedAt: -1 &#125;</code> (Op 8 company page &amp; Op 10 fan-out update).
</p>
<div class="growth-box">
  <strong>Growth Check — <code>vacancies</code>:</strong> Only two bounded arrays exist: <code>skills[]</code> (max 20 tags, ~0.5 KB) and
  <code>requirements[]</code> (max 15 bullets, ~3 KB). Neither grows over time; applications and bookmarks are stored outside this document.
  Maximum realistic document size is <strong>~10 KB</strong> (0.06% of 16 MB).
</div>

<!-- ==================== CONTENT PAGE 5: STEP 3 (CANDIDATES) ==================== -->
<div class="section-break"></div>
<h2>3.3 Collection: <code>candidates</code></h2>
<table class="compact">
  <thead>
    <tr><th style="width:24%">Field</th><th style="width:16%">BSON Type</th><th style="width:8%">Req.</th><th style="width:52%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>fullName</code></td><td>string</td><td>Yes</td><td>2–100 chars</td></tr>
    <tr><td><code>email</code></td><td>string</td><td>Yes</td><td>Unique, lowercase valid email address</td></tr>
    <tr><td><code>phone</code></td><td>string</td><td>No</td><td>E.164 format (e.g., <code>+77015551234</code>)</td></tr>
    <tr><td><code>city</code></td><td>string</td><td>Yes</td><td>2–60 chars</td></tr>
    <tr><td><code>headline</code></td><td>string</td><td>No</td><td>Short profile tagline, max 120 chars</td></tr>
    <tr><td><code>summary</code></td><td>string</td><td>No</td><td>Bio / career summary, max 2,000 chars</td></tr>
    <tr><td><code>expectedSalary</code></td><td>object</td><td>No</td><td><code>min</code> (int32 ≥ 0), <code>currency</code> (<code>KZT</code>/<code>USD</code>/<code>EUR</code>)</td></tr>
    <tr><td><code>skills</code></td><td>array&lt;string&gt;</td><td>Yes</td><td>0–30 skill tags (each ≤ 40 chars)</td></tr>
    <tr><td><code>experience</code></td><td>array&lt;object&gt;</td><td>No</td><td>0–20 items: <code>&#123; companyName, role, startYear, endYear|null, isCurrent &#125;</code></td></tr>
    <tr><td><code>education</code></td><td>array&lt;object&gt;</td><td>No</td><td>0–10 items: <code>&#123; institution, degree, graduationYear &#125;</code></td></tr>
    <tr><td><code>resumeUrl</code></td><td>string</td><td>No</td><td>HTTPS URL to latest PDF resume</td></tr>
    <tr><td><code>savedVacancyIds</code></td><td>array&lt;ObjectId&gt;</td><td>Yes</td><td>M:N reference list of bookmarked vacancies; <strong>hard cap ≤ 100</strong></td></tr>
    <tr><td><code>openToWork</code></td><td>bool</td><td>Yes</td><td>Visibility toggle (default <code>true</code>)</td></tr>
    <tr><td><code>createdAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-tight" style="font-size:5.2pt; line-height:1.12; columns:2; column-gap:12px;">{sample_candidates}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 7 (bookmark toggle), Op 10-like profile edits (rare fan-out to recent <code>applications.candidate</code>). &nbsp;|&nbsp;
  <strong>Planned Indexes:</strong> <code>&#123; email: 1 &#125;</code> (unique login/lookup); <code>&#123; openToWork: 1, city: 1, skills: 1 &#125;</code> (future recruiter talent search).
</p>
<div class="growth-box">
  <strong>Growth Check — <code>candidates</code>:</strong> Every array is strictly bounded in application validation:
  <code>skills[]</code> ≤ 30 (~0.8 KB), <code>experience[]</code> ≤ 20 (~3 KB), <code>education[]</code> ≤ 10 (~1.2 KB), and
  <code>savedVacancyIds[]</code> ≤ 100 ObjectIds (100 × 12 bytes = <strong>1.2 KB</strong>). When a candidate attempts to save a 101st vacancy,
  the oldest bookmark is evicted or the user is prompted to remove one (or, at scale, bookmarks move to a <code>saved_vacancies</code> collection).
  Worst-case document size is <strong>~9 KB</strong> (0.06% of 16 MB).
</div>

<div class="callout warn" style="margin-top:8px;">
  <strong>Why <code>savedVacancyIds</code> uses <code>ObjectId</code>s instead of full vacancy snapshots:</strong>
  Bookmarks only need to check “is this vacancy saved?” (<code>$in</code>) and display a short list fetched from <code>vacancies</code>
  by <code>_id</code>. Embedding full vacancy descriptions inside every candidate would bloat documents by 300+ KB and cause massive
  staleness when vacancies close or change salary.
</div>

<h2>3.4 Collection Index Coverage Check (Cross-Reference to Step 1)</h2>
<p>Every planned index directly serves at least one ranked operation from Step 1 — no speculative or unused indexes are created.</p>
<table class="compact">
  <thead>
    <tr><th style="width:16%">Collection</th><th style="width:42%">Planned Index Key Pattern</th><th style="width:16%">Type</th><th style="width:26%">Step 1 Operation(s) Served</th></tr>
  </thead>
  <tbody>
    <tr><td><code>companies</code></td><td><code>&#123; slug: 1 &#125;</code></td><td>Unique</td><td>Op 8 (company profile URL)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125;</code></td><td>Compound (ESR)</td><td>Op 1 (main search feed)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; status: 1, skills: 1, "salary.min": 1 &#125;</code></td><td>Multikey</td><td>Op 1 (skill + salary filter)</td></tr>
    <tr><td><code>vacancies</code></td><td><code>&#123; "company._id": 1, status: 1, publishedAt: -1 &#125;</code></td><td>Compound</td><td>Op 8 &amp; Op 10 (fan-out)</td></tr>
    <tr><td><code>candidates</code></td><td><code>&#123; email: 1 &#125;</code></td><td>Unique</td><td>Auth / profile lookup (Op 7)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "vacancy._id": 1, "candidate._id": 1 &#125;</code></td><td>Unique</td><td>Op 3 (prevent duplicate apply)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "vacancy._id": 1, status: 1, appliedAt: -1 &#125;</code></td><td>Compound (ESR)</td><td>Op 4 (recruiter pipeline)</td></tr>
    <tr><td><code>applications</code></td><td><code>&#123; "candidate._id": 1, appliedAt: -1 &#125;</code></td><td>Compound</td><td>Op 5 (candidate dashboard)</td></tr>
  </tbody>
</table>
<p class="meta-line">
  <em>ESR Rule Check:</em> In Op 1 and Op 4 compound indexes, Equality fields (<code>status</code>, <code>city</code>, <code>vacancy._id</code>)
  precede Sort fields (<code>publishedAt: -1</code>, <code>appliedAt: -1</code>) and Range fields (<code>salary.min</code>), avoiding in-memory sorts.
</p>

<!-- ==================== CONTENT PAGE 6: STEP 3 (APPLICATIONS) ==================== -->
<div class="section-break"></div>
<h2>3.5 Collection: <code>applications</code> (Unbounded Growth Collection)</h2>
<table class="compact">
  <thead>
    <tr><th style="width:24%">Field</th><th style="width:16%">BSON Type</th><th style="width:8%">Req.</th><th style="width:52%">Allowed Values / Constraints</th></tr>
  </thead>
  <tbody>
    <tr><td><code>_id</code></td><td>ObjectId</td><td>Yes</td><td>Primary key, auto-generated</td></tr>
    <tr><td><code>vacancy</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, title, city, companyName &#125;</code></td></tr>
    <tr><td><code>candidate</code></td><td>object</td><td>Yes</td><td>Ext. Ref: <code>&#123; _id: ObjectId, fullName, headline, city, skills[≤ 8] &#125;</code></td></tr>
    <tr><td><code>coverLetter</code></td><td>string</td><td>No</td><td>Candidate message, max 2,000 chars</td></tr>
    <tr><td><code>resumeUrl</code></td><td>string</td><td>Yes</td><td>Snapshot URL of resume submitted at apply time</td></tr>
    <tr><td><code>status</code></td><td>string</td><td>Yes</td><td>Enum: <code>submitted</code>, <code>screening</code>, <code>interview</code>, <code>offer</code>, <code>hired</code>, <code>rejected</code>, <code>withdrawn</code></td></tr>
    <tr><td><code>statusHistory</code></td><td>array&lt;object&gt;</td><td>Yes</td><td>1–20 items: <code>&#123; status, changedAt: date, changedBy &#125;</code> (<code>candidate</code>|<code>recruiter</code>|<code>system</code>)</td></tr>
    <tr><td><code>interviews</code></td><td>array&lt;object&gt;</td><td>Yes</td><td>0–10 embedded rounds (typical 0–6): <code>round</code> (int32 1–10), <code>type</code> (<code>hr_screen</code>|<code>technical</code>|<code>system_design</code>|<code>final</code>), <code>interviewerName</code>, <code>scheduledAt</code> (date), <code>durationMin</code> (15–240), <code>meetingUrl</code>, <code>outcome</code> (<code>pending</code>|<code>passed</code>|<code>failed</code>|<code>no_show</code>|<code>cancelled</code>), <code>feedback</code> (string|null, ≤ 1,500 chars)</td></tr>
    <tr><td><code>appliedAt</code>, <code>updatedAt</code></td><td>date</td><td>Yes</td><td>UTC timestamps</td></tr>
  </tbody>
</table>
<pre class="sample-tight" style="font-size:5.25pt; line-height:1.12; columns:2; column-gap:12px;">{sample_applications}</pre>
<p class="meta-line">
  <strong>Operations:</strong> Op 3 (submit), Op 4 (recruiter list by vacancy &amp; status), Op 5 (candidate “My Applications”), Op 6 (schedule/update interview + status).
</p>
<p class="meta-line">
  <strong>Planned Indexes:</strong>
  <code>&#123; "vacancy._id": 1, "candidate._id": 1 &#125;</code> (unique — Op 3 dedup);
  <code>&#123; "vacancy._id": 1, status: 1, appliedAt: -1 &#125;</code> (Op 4);
  <code>&#123; "candidate._id": 1, appliedAt: -1 &#125;</code> (Op 5).
</p>
<div class="growth-box">
  <strong>Growth Check — <code>applications</code>:</strong> Although the <em>collection</em> grows without limit (300k → 1.35M docs/year),
  each <em>individual document</em> stays strictly bounded:
  <ul>
    <li><code>interviews[]</code>: typical 0–6 rounds, hard cap <strong>10</strong> (even with max 1,500-char feedback each ≈ 17 KB upper bound; avg &lt; 1 KB).</li>
    <li><code>statusHistory[]</code>: finite hiring workflow (7 states), hard cap <strong>20</strong> entries (~1.4 KB max); any extra audit events overflow to a separate <code>application_audit_log</code> collection.</li>
    <li><code>candidate.skills[]</code>: truncated to top <strong>8</strong> relevant skills in the Extended Reference (~0.2 KB).</li>
  </ul>
  Worst-case document size stays <strong>&lt; 22 KB</strong> (avg ~2.6 KB), which is <strong>0.14% of the 16 MB limit</strong>.
</div>

<!-- ==================== CONTENT PAGE 7: STEP 4 (DESIGN PATTERNS) ==================== -->
<div class="section-break"></div>
<h1><span class="step-pill">Step 4</span> Apply Schema Design Patterns</h1>
<p>
  Two MongoDB schema design patterns from the official documentation directly eliminate bottlenecks identified in Step 1.
  Each pattern shows the document <strong>before and after</strong>, names the exact operations it improves, and states the trade-off accepted.
</p>

<h2>4.1 Pattern 1 — Extended Reference Pattern</h2>
<p>
  <strong>Problem from Step 1:</strong> On the hottest read paths, Op 1 (120/s) and Op 2 (180/s) display a vacancy’s company name,
  logo, and verified badge. Likewise, Op 4 (40/s) shows candidate summaries on every applicant row, and Op 5 (35/s) shows
  vacancy/company summaries in “My Applications”. With plain ObjectId references, every call would require a cross-collection <code>$lookup</code>.
</p>

<div class="two-col">
  <div class="col-card">
    <strong class="hdr">BEFORE — Plain Reference (requires <code>$lookup</code>)</strong>
<pre class="before">// vacancies document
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
  <div class="col-card">
    <strong class="hdr">AFTER — Extended Reference (single-doc read)</strong>
<pre class="after">// vacancies document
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
  <li><strong>Operations Improved:</strong> <strong>Op 1</strong> (120/s), <strong>Op 2</strong> (180/s), <strong>Op 4</strong> (40/s), and <strong>Op 5</strong> (35/s) — ~375 peak reads/s become zero-<code>$lookup</code> single-collection queries, cutting p95 latency well below the 40–100 ms targets.</li>
  <li><strong>Price Paid (Trade-off):</strong> Data duplication and <strong>fan-out write amplification</strong>. When a company renames itself or updates its logo (Op 10, only 30/day), a background job executes <code>updateMany</code> on <code>vacancies</code> (typically 10–18 docs per company) and optionally on open <code>applications</code>. Temporary staleness for a few seconds is acceptable. Similarly, when a candidate updates their headline, historical closed applications keep the snapshot from apply time while active ones refresh asynchronously.</li>
</ul>

<h2>4.2 Pattern 2 — Computed Pattern</h2>
<p>
  <strong>Problem from Step 1:</strong> Every vacancy page view (Op 2, 180/s) displays the total applicant count (e.g., “42 applicants”),
  and every company profile view (Op 8, 15/s) displays the number of active open roles (e.g., “14 open vacancies”).
  Running <code>countDocuments()</code> across 1.35M <code>applications</code> documents 180 times per second wastes CPU and index scans.
</p>

<div class="two-col">
  <div class="col-card">
    <strong class="hdr">BEFORE — Count on Every Read (expensive scan)</strong>
<pre class="before">// vacancies document (no stored counter)
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "status": "active"
}}
// Op 2 must run an extra query every time:
db.applications.countDocuments({{
  "vacancy._id": ObjectId("673a1f004b8e2c001a9c1001")
}});

// companies document (no openVacanciesCount)
// Op 8 must run an extra query every time:
db.vacancies.countDocuments({{
  "company._id": ObjectId("673a1e104b8e2c001a9c0001"),
  "status": "active"
}});</pre>
  </div>
  <div class="col-card">
    <strong class="hdr">AFTER — Precomputed Counters (O(1) read)</strong>
<pre class="after">// vacancies document (embeds computed stats)
{{
  "_id": ObjectId("673a1f004b8e2c001a9c1001"),
  "title": "Senior Backend Engineer (Go / MongoDB)",
  "status": "active",
  "stats": {{
    "applicationsCount": 42,
    "viewsCount": 1180
  }}
}}

// companies document (embeds open counter)
{{
  "_id": ObjectId("673a1e104b8e2c001a9c0001"),
  "name": "SteppePay Technologies",
  "openVacanciesCount": 14
}}</pre>
  </div>
</div>

<ul>
  <li><strong>Operations Improved:</strong> <strong>Op 2</strong> (180/s) drops from 2 queries to <strong>1 single-document read</strong>; <strong>Op 8</strong> (15/s) reads <code>openVacanciesCount</code> directly from <code>companies</code> without aggregating all vacancies.</li>
  <li><strong>Price Paid (Trade-off):</strong> One extra atomic <code>$inc</code> write per new application (Op 3, 15/s) and per vacancy status change (Op 9, 400/day). Without a multi-document transaction, a process crash between <code>insertOne</code> and <code>$inc</code> can introduce temporary ±1 drift. Because an approximate applicant badge tolerates brief inaccuracy, this is mitigated cheaply with a nightly reconciliation aggregation job (or wrapped in a transaction when strict accuracy is required).</li>
</ul>

<div class="callout">
  <strong>Why these two patterns fit WorkBridge’s workload (and why others were skipped):</strong>
  <em>Bucket Pattern</em> was not needed because WorkBridge has no IoT/time-series event stream (unlike plays or sensor readings).
  <em>Outlier Pattern</em> was avoided because <code>savedVacancyIds</code> is strictly capped at 100 and <code>interviews</code> at 10.
  <em>Subset Pattern</em> could be added later if company bios or recruiter notes grow huge, but today full vacancy documents are only ~3.5 KB.
</div>

<!-- ==================== CONTENT PAGE 8: STEP 5 (QUERIES & EVALUATION) ==================== -->
<div class="section-break"></div>
<h1><span class="step-pill">Step 5</span> Evaluate the Model</h1>

<h2>5.1 Queries for the Three Most Important Operations</h2>
<p>
  Every query below uses valid <code>mongosh</code> syntax and matches the exact field names, nesting, and <code>ObjectId</code>s from
  <code>data/samples/*.json</code>. None of the top three operations requires a <code>$lookup</code>.
</p>

<h3>Operation 1 — Search &amp; filter active vacancies (Read · 120/s peak · &lt; 50 ms)</h3>
<pre class="query">// Single-collection read, 0 $lookup. Uses compound index:
// &#123; status: 1, city: 1, workMode: 1, publishedAt: -1 &#125; (or multikey skills index).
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
// Extended Reference supplies company summary; Computed pattern supplies applicant count.
db.vacancies.findOne(
  &#123; _id: ObjectId("673a1f004b8e2c001a9c1001") &#125;,
  &#123;
    title: 1, city: 1, workMode: 1, employmentType: 1, experienceLevel: 1,
    salary: 1, skills: 1, description: 1, requirements: 1,
    company: 1, stats: 1, status: 1, publishedAt: 1, expiresAt: 1
  &#125;
);</pre>

<h3>Operation 3 — Submit a new job application (Write · 15/s peak · Durable <code>w: "majority"</code>)</h3>
<pre class="query">// Step A: Insert durable application (unique idx &#123; "vacancy._id": 1, "candidate._id": 1 &#125; rejects duplicates)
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
    statusHistory: [&#123; status: "submitted", changedAt: new Date("2026-12-27T13:30:00Z"), changedBy: "candidate" &#125;],
    interviews: [],
    appliedAt: new Date("2026-12-27T13:30:00Z"),
    updatedAt: new Date("2026-12-27T13:30:00Z")
  &#125;,
  &#123; writeConcern: &#123; w: "majority" &#125; &#125;
);

// Step B: Increment Computed counter (run in replica-set transaction if zero drift is required)
db.vacancies.updateOne(
  &#123; _id: ObjectId("673a1f004b8e2c001a9c1001") &#125;,
  &#123; $inc: &#123; "stats.applicationsCount": 1 &#125; &#125;,
  &#123; writeConcern: &#123; w: "majority" &#125; &#125;
);</pre>

<div class="callout neutral">
  <strong>Bonus sanity check — Operation 6 (Atomic Interview Scheduling):</strong>
  Because <code>interviews[]</code> is embedded, scheduling a round and advancing status executes as one atomic <code>updateOne</code>:
  <code>db.applications.updateOne(&#123; _id: ObjectId("673a21004b8e2c001a9c3001") &#125;, &#123; $push: &#123; interviews: newRound, statusHistory: evt &#125;, $set: &#123; status: "interview", updatedAt: now &#125; &#125;)</code>.
  In a relational database this would require a transaction spanning <code>interviews</code>, <code>applications</code>, and <code>status_history</code>.
</div>

<!-- ==================== CONTENT PAGE 9: CRITICAL EVALUATION & AI USAGE ==================== -->
<div class="section-break"></div>
<h2>5.2 Comparison with a Relational Design (SQL)</h2>
<p>
  In a normalized 3NF PostgreSQL/MySQL schema, the same WorkBridge domain requires <strong>9 tables</strong>:
  <code>companies</code>, <code>vacancies</code>, <code>vacancy_skills</code>, <code>candidates</code>, <code>candidate_experience</code>,
  <code>candidate_education</code>, <code>saved_vacancies</code> (M:N join table), <code>applications</code> (plus <code>status_history</code>),
  and <code>interviews</code>. In MongoDB, our CRD consolidates these into <strong>4 collections</strong>.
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
      <td><strong>Op 1 &amp; Op 2<br>(Hot Vacancy Reads)</strong></td>
      <td><code>JOIN companies</code> + <code>JOIN vacancy_skills</code> + <code>COUNT(applications)</code> on every request.</td>
      <td><strong>Single-collection query</strong> (0 <code>$lookup</code>); company badge &amp; applicant count live right inside <code>vacancies</code>.</td>
    </tr>
    <tr>
      <td><strong>Op 4 &amp; Op 5<br>(Pipelines / Dashboards)</strong></td>
      <td>Multi-table <code>JOIN</code> across <code>applications</code>, <code>candidates</code>, <code>vacancies</code>, <code>companies</code>, and <code>interviews</code>.</td>
      <td><strong>Single-collection query</strong> using Extended References and embedded <code>interviews[]</code>.</td>
    </tr>
    <tr>
      <td><strong>Op 6<br>(Schedule Interview)</strong></td>
      <td>Transaction across <code>interviews</code> + <code>applications</code> + <code>status_history</code>.</td>
      <td><strong>Single-document atomic update</strong> (no multi-doc transaction required).</td>
    </tr>
    <tr>
      <td><strong>Op 10<br>(Rename Company)</strong></td>
      <td>Updates <strong>1 row</strong> in <code>companies</code>; immediately reflected everywhere.</td>
      <td>Requires <strong>fan-out <code>updateMany</code></strong> on <code>vacancies</code> and active <code>applications</code>; brief eventual consistency.</td>
    </tr>
    <tr>
      <td><strong>Ad-hoc Analytics</strong></td>
      <td>Strong (e.g., “avg interviews by interviewer across all companies”).</td>
      <td>Harder — requires <code>$unwind: "$interviews"</code> across 1.35M documents (acceptable for rare BI reports).</td>
    </tr>
    <tr>
      <td><strong>Integrity Constraints</strong></td>
      <td>Native foreign keys &amp; cascading updates enforced by DBMS.</td>
      <td>No native FK constraints; application logic + JSON Schema validation + nightly reconciliation enforce rules.</td>
    </tr>
  </tbody>
</table>

<h2>5.3 Advantages Gained vs. Costs Accepted</h2>
<div class="two-col">
  <div class="col-card" style="border-top:3px solid #0f766e;">
    <strong class="hdr">Advantages Gained</strong>
    <ul>
      <li><strong>Single-document hot reads:</strong> Top 5 reads (~375/s peak) hit exactly one collection with zero <code>$lookup</code>.</li>
      <li><strong>Atomic business updates:</strong> Adding an interview round, appending status history, and changing <code>status</code> happen atomically (Op 6).</li>
      <li><strong>Simple O(1) counters:</strong> Precomputed <code>applicationsCount</code> and <code>openVacanciesCount</code> avoid repeated counts on 1.35M rows.</li>
      <li><strong>Predictable document bounds:</strong> Every embedded array is explicitly capped; max document size stays &lt; 22 KB (≪ 16 MB).</li>
      <li><strong>Clean horizontal scaling path:</strong> <code>applications</code> can later be sharded by <code>vacancy._id</code> if volume grows 100×.</li>
    </ul>
  </div>
  <div class="col-card" style="border-top:3px solid #d97706;">
    <strong class="hdr">Costs Accepted</strong>
    <ul>
      <li><strong>Duplicated metadata:</strong> Company name/logo/verified and candidate headline/skills are copied in Extended References.</li>
      <li><strong>Harder update propagation:</strong> Op 10 (company rename) needs an async fan-out job across <code>vacancies</code> and <code>applications</code>.</li>
      <li><strong>Eventual consistency:</strong> Brief lag on renamed company logos and possible ±1 drift on Computed counters without transactions.</li>
      <li><strong>Manual referential integrity:</strong> Application code must verify IDs exist and handle deleted/archived vacancies cleanly.</li>
      <li><strong>Slower cross-company interview queries:</strong> Listing all upcoming interviews for a single interviewer requires <code>$unwind</code> + index or a future dedicated calendar projection.</li>
    </ul>
  </div>
</div>

<h2>5.4 Chosen Approach (from Yulia Genkina’s Talk)</h2>
<p>
  Among the three modeling postures from Yulia Genkina’s talk — <em>(1) the simpler model</em> (mostly references, normalized like SQL),
  <em>(2) a bit of both</em> (selective embedding + targeted references + light patterns), and
  <em>(3) the most performant model</em> (heavy denormalization and pre-materialized views) — WorkBridge chooses
  <strong>“a bit of both”</strong>.
</p>
<p>
  <strong>Why it fits our size and workload:</strong> At ~4.5 GB after one year and ~375 peak reads/s, WorkBridge does not justify the
  engineering complexity and write fragility of extreme denormalization (such as duplicating full company bios or pre-building separate
  read-model collections per screen). At the same time, a purely normalized 5-collection model would force <code>$lookup</code> joins and
  <code>countDocuments()</code> scans on every single search card and vacancy page view (Ops 1 &amp; 2). Combining 4 core collections with
  embedded bounded arrays (<code>interviews[]</code>, <code>savedVacancyIds[]</code>), targeted Extended References, and two Computed counters
  hits the sweet spot of low latency, atomic updates, and maintainable consistency.
</p>

<h2>5.5 Adaptation Preview (Defense Readiness)</h2>
<ul style="font-size:7.8pt;">
  <li><strong>If a company grows to 10,000+ vacancies (instead of 200):</strong> The model handles this cleanly because <code>vacancies</code> is already a separate collection — no unbounded array breaks. However, Op 10 (company rename fan-out) would hit 10,000 docs, so we would queue batched updates or keep only <code>company._id</code> + CDN-cached logo URLs.</li>
  <li><strong>If candidates save 100,000 vacancies (instead of ≤ 100):</strong> Embedding <code>savedVacancyIds[]</code> inside <code>candidates</code> would exceed ~1.2 MB and slow profile reads. We would extract a dedicated <code>saved_vacancies</code> collection (<code>&#123; candidateId, vacancyId, savedAt &#125;</code>) with a unique compound index.</li>
  <li><strong>If interviewers need a global calendar read at 100/s:</strong> We would extract <code>interviews</code> back into its own collection (or add a materialized schedule projection) indexed by <code>&#123; interviewerName: 1, scheduledAt: 1 &#125;</code>, removing the need for <code>$unwind</code> on 1.35M applications.</li>
</ul>

<p class="meta-line" style="margin-top:14px; padding-top:8px; border-top:1px solid #cbd5e1; text-align:center; color:#64748b;">
  End of Report · WorkBridge Job Portal (Topic #11) · Deliverables: <code>docs/a3/erd.(svg|png|drawio)</code>, <code>docs/a3/crd.(svg|png|drawio)</code>, <code>data/samples/*.json</code>
</p>

</body>
</html>
"""

out = DOCS / "report.html"
out.write_text(html, encoding="utf-8")
print(f"Wrote {out} ({len(html):,} bytes)")
