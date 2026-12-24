<a href="https://github.com/emircand?tab=repositories"><img src="assets/town.svg" width="100%" alt="Animated pixel art street in Ankara titled Emircan Demirel. A character and a white Angora cat walk past five buildings, one per app, as the day turns to night."></a>

I'm a software engineer in Ankara, mostly on the Java side of the backend. At **KEY Software Solutions** I build Spring Boot services for a bank appraisal platform. Before that, at **GİB Teknoloji**, I worked on an HR platform serving 40,000+ public employees and on moving legacy Java to Spring Boot.

The buildings on this street are apps I built myself. Behind each door is the engineering decision I'd want to talk about.

### Knock on a door

<details open>
<summary><b>Araç Takip</b> · runs a fleet of waste collection trucks</summary>
<br>
<p><a href="https://github.com/emircand/arac-takip"><img src="assets/arac-takip.svg" width="100%" alt="A teal garage with a green waste truck parked outside. Built with React, Spring Boot and Postgres."></a></p>

Trips, fuel, vehicle documents, breakdowns and the parts depot in one place. React 19 in front, Spring Boot and PostgreSQL behind.

**Under the hood.** Every truck is measured against itself. PostgreSQL window functions give each one a three month moving average of litres per 100 km, and the distance from that average, as a percentage and a z-score, sets its risk level. A trip that starts more than 50 km away from the last odometer reading is saved, but flagged.

**[Go inside →](https://github.com/emircand/arac-takip)**
</details>

<details>
<summary><b>Maliyet Analizi</b> · prices a building from the ministry's PDFs</summary>
<br>
<p><a href="https://github.com/emircand/maliyet-analizi"><img src="assets/maliyet-analizi.svg" width="100%" alt="A construction site where a crane lifts a crate marked with the lira sign. PDF in, Python, Excel out."></a></p>

A desktop tool for construction estimates in Turkey. It reads the official unit price analyses and current price lists from PDF, matches them line by line and writes a recalculated Excel sheet.

**In the foundations.** A PDF has no tables, only words with coordinates. The parser groups words into rows by height, takes the column edges from each table's own header and spreads the pages over several processes. Then it redoes the arithmetic. Across the 1,410 pages and 1,879 analyses of the 2026 books, all but six reconcile with the printed totals. The app warns about those six, so a misread row doesn't pass silently.

**[Go inside →](https://github.com/emircand/maliyet-analizi)**
</details>

<details>
<summary><b>Sümen</b> · a lawyer's whole case file on one desk</summary>
<br>
<p><img src="assets/sumen.svg" width="100%" alt="A stone law office with arched windows, a swinging pair of scales and papers flying in. Built with Rust, Tauri and React."></p>

A local desktop app that opens every document in a case, whatever the format, next to its calendar, notes, expenses and search.

**In the archive.** Each operation is declared once in Rust, with its input, its output and whether it is destructive. A macro turns that declaration into the desktop command, the TypeScript types and, where allowed, an MCP tool, so the interface and an AI client share one contract. Search folds Turkish letters before indexing: typing "isik" finds IŞIK, and the result keeps its original spelling.

The door is locked: private repo.
</details>

<details>
<summary><b>Budgy</b> · a budget that stays on your computer</summary>
<br>
<p><img src="assets/budgy.svg" width="100%" alt="A small bank with a round vault door, a spinning coin on the roof and hedges clipped into a rising bar chart. Built with Spring Boot, React and SQLite."></p>

Income, spending, instalments, cash flow and investments in a local desktop app. The API contract comes first; Spring Boot and React are both written against it.

**In the vault.** All data lives in one SQLite file. Spring Boot runs beside the window as a local process that listens only on 127.0.0.1 and refuses calls without a token. Money is stored as whole kuruş, never as floating point, and a purchase split into instalments always adds back up: the spare kuruş go to the first ones. Totals are derived when read, not stored, and a double entry ledger cross-checks them.

The door is locked: private repo.
</details>

<details>
<summary><b>Bağlama Öğrenici</b> · a practice room for the bağlama</summary>
<br>
<p><img src="assets/baglama.svg" width="100%" alt="A timber framed Ankara house at night, windows lit, notes drifting off the roof and a giant bağlama leaning beside it. Built with Rust, Tauri and SQLite."></p>

Lessons, scores, a metronome that knows its usuls and a tuner that listens through the microphone.

**Behind the strings.** Twelve semitones can't spell a bağlama scale, so a pitch can move by commas, each 1/53 of an octave. Note lengths are exact fractions, which keeps a 9/8 aksak from drifting. The tuner runs YIN pitch detection in Rust, and the audio callback allocates no memory and takes no locks, so a busy screen doesn't disturb the beat.

The door is locked: private repo.
</details>

### Inventory

<img src="assets/inventory.svg" width="100%" alt="Java, Spring, React, TypeScript, Rust, Tauri, Python, Postgres, SQLite and Docker.">

The bag also holds CQRS, Oracle, Redis, Liquibase, Testcontainers, GitLab CI/CD, Kubernetes and Argo CD.

### Say hello

<a href="https://linkedin.com/in/emircand"><img src="assets/linkedin.svg" width="49%" alt="LinkedIn"></a> <a href="mailto:emircandemirel@yahoo.com"><img src="assets/mail.svg" width="49%" alt="Email emircandemirel@yahoo.com"></a>

<img src="assets/bench.svg" width="100%" alt="The cat asleep on a bench under the stars.">

<details>
<summary>Every pixel here comes from <a href="pixel"><code>pixel/</code></a>, plain Python that writes SVG.</summary>
<br>

Each building is a Python function that sets pixels on a grid. The exporter merges neighbouring pixels into rectangles and writes a path per colour, which keeps the whole 55 second walk under 200 KB. The movement is CSS keyframes on one shared timeline. There is no JavaScript, font or outside request, because an image in a README can use none of them, and anyone who asks their system for less motion gets a still street.
</details>
