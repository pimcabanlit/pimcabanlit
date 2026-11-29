<!-- Profile README for github.com/pimcabanlit · lives in the pimcabanlit/pimcabanlit repo -->

<!-- ─────────────────────────────  BANNER  ───────────────────────────── -->
<a href="https://github.com/pimcabanlit">
  <img src="./assets/banner.svg" width="100%" alt="Pim Cabanlit · Trustworthy AI · Multi-agent systems · Philippines · Models write, code checks, people approve" />
</a>

<!-- ─────────────────────────  TYPING TAGLINE  ───────────────────────── -->
<div align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3200&pause=900&color=2BB3A3&center=true&vCenter=true&width=820&height=50&lines=Grand+Prize+%C2%B7+Inside+the+Game+Hackathon+%C2%B7+Microsoft+%C3%97+Premier+League;Models+write.+Code+checks.+People+approve.;Multi-agent+systems+on+Azure%2C+Firebase+and+Claude;Building+from+the+Philippines" alt="Rotating tagline" />
</div>

<!-- ─────────────────────────────  BADGES  ───────────────────────────── -->
<div align="center">
  <a href="https://techcommunity.microsoft.com/blog/azure-events/announcing-the-inside-the-game-developer-hackathon-winners/4574639"><img src="https://img.shields.io/badge/%F0%9F%8F%86%20GRAND%20PRIZE-Inside%20the%20Game%20Hackathon-F2A93B?style=for-the-badge&labelColor=12151C" alt="Grand Prize, Inside the Game Hackathon" /></a>
  <img src="https://komarev.com/ghpvc/?username=pimcabanlit&label=PROFILE+VIEWS&color=2BB3A3&style=for-the-badge" alt="Profile views" />
  <img src="https://img.shields.io/github/followers/pimcabanlit?label=FOLLOWERS&style=for-the-badge&color=4C8DF6&labelColor=12151C" alt="Followers" />
</div>

<p align="center">
  <sub><a href="#about"><b>About</b></a> &nbsp;·&nbsp; <a href="#featured"><b>Featured Build</b></a> &nbsp;·&nbsp; <a href="#builds"><b>More Builds</b></a> &nbsp;·&nbsp; <a href="#stack"><b>Stack</b></a> &nbsp;·&nbsp; <a href="#stats"><b>Stats</b></a></sub>
</p>

<img src="./assets/divider.svg" width="100%" alt="" />

<!-- ─────────────────────────────  ABOUT  ────────────────────────────── -->
<div id="about"></div>

<h2 align="center">About Me</h2>

```yaml
name:      Pim Cabanlit
based:     Philippines
builds:    multi-agent systems where code checks what the model says
latest:    Grand Prize, First Place · Inside the Game: Developer Hackathon
           (Microsoft × Premier League, winners announced at Microsoft Ignite 2026)
building:  Kako · a household financial planner that remembers why
rule:      the model writes · code checks every number · a person approves
```

I like AI features that can show their work. Every project below has the same shape: a model drafts,
plain deterministic code recomputes the facts, and a person signs off before anything reaches a user.

<img src="./assets/divider.svg" width="100%" alt="" />

<!-- ─────────────────────────  FEATURED BUILD  ───────────────────────── -->
<div id="featured"></div>

<h2 align="center">Featured Build</h2>

<table>
  <tr>
    <td>
      <h3 align="center">🏆 <a href="https://github.com/pimcabanlit/pitch-ledger">Pitch Ledger</a></h3>
      <p align="center">
        <b>Grand Prize, First Place</b> · <a href="https://techcommunity.microsoft.com/blog/azure-events/announcing-the-inside-the-game-developer-hackathon-winners/4574639">Inside the Game: Developer Hackathon</a>, presented by Microsoft and the Premier League
      </p>
      <p align="center">
        <i>Audited match intelligence. AI tells the football story; plain code computes every number,<br/>and an Auditor agent checks the story against those numbers before anything airs.</i>
      </p>
      <img src="./assets/pitch-ledger-flow.svg" width="100%" alt="How Pitch Ledger works: match events, stats engine, Explainer agent, Auditor agent, producer, ledger" />
      <table align="center">
        <tr>
          <td align="center" width="25%"><h2>54</h2><sub>moments flagged in the demo match</sub></td>
          <td align="center" width="25%"><h2>17</h2><sub>aired after audit and producer approval</sub></td>
          <td align="center" width="25%"><h2>~$0.07</h2><sub>model cost for the whole match</sub></td>
          <td align="center" width="25%"><h2>1 / 1</h2><sub>planted false stat caught by the Auditor</sub></td>
        </tr>
      </table>
      <ul>
        <li><b>Match Lab</b> simulates full matches between six fictional clubs, about 125,000 events and tracking rows each, with planted scenarios (a late collapse, a switch to a high press) that the engine has to find.</li>
        <li><b>Five agents</b> on Microsoft Agent Framework and Foundry. The Explainer drafts, the Auditor recomputes every figure through a read-only MCP stats server, and the Personalizer and Translator write five audience modes in English, Spanish and Filipino.</li>
        <li><b>Studio</b> (Next.js): a match centre that replays the game on a 2D pitch with broadcast captions, and a producer console to approve or block each insight.</li>
        <li><b>Keyless on Azure</b>: Container Apps with one managed identity and no stored secrets, scaling to zero when idle.</li>
      </ul>
      <p align="center">
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
        <img src="https://img.shields.io/badge/Microsoft%20Foundry-0078D4?style=flat-square&logoColor=white" alt="Microsoft Foundry" />
        <img src="https://img.shields.io/badge/Agent%20Framework-5C2D91?style=flat-square&logoColor=white" alt="Microsoft Agent Framework" />
        <img src="https://img.shields.io/badge/Event%20Hubs-0078D4?style=flat-square&logoColor=white" alt="Azure Event Hubs" />
        <img src="https://img.shields.io/badge/Data%20Explorer-0078D4?style=flat-square&logoColor=white" alt="Azure Data Explorer" />
        <img src="https://img.shields.io/badge/Container%20Apps-0078D4?style=flat-square&logoColor=white" alt="Azure Container Apps" />
        <img src="https://img.shields.io/badge/MCP-12151C?style=flat-square&logoColor=white" alt="MCP" />
        <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js" />
      </p>
      <p align="center">
        <a href="https://github.com/pimcabanlit/pitch-ledger"><b>View the code</b></a> &nbsp;·&nbsp;
        <a href="https://techcommunity.microsoft.com/blog/azure-events/announcing-the-inside-the-game-developer-hackathon-winners/4574639"><b>Read the winners announcement</b></a>
      </p>
    </td>
  </tr>
</table>

<img src="./assets/divider.svg" width="100%" alt="" />

<!-- ──────────────────────────  MORE BUILDS  ─────────────────────────── -->
<div id="builds"></div>

<h2 align="center">More Builds</h2>

<table align="center">
  <tr>
    <td valign="top" width="50%">
      🌀 <a href="https://github.com/pimcabanlit/babala"><b>Babala</b></a> &nbsp;<sub>#BuildHybridAI 2026</sub><br/>
      Typhoon alerts that still work when the signal drops. Gemini Nano drafts on the laptop, a TypeScript checker compares every figure with the official bulletin, an officer approves, and residents open the alert offline.
      <a href="https://babala-hybrid.web.app">Live</a> · <a href="https://youtu.be/bqo5J4z8dFM">Demo video</a><br/>
      <sub>TypeScript · Firebase AI Logic · Gemini Nano · Firestore · PWA</sub>
    </td>
    <td valign="top" width="50%">
      📊 <a href="https://github.com/pimcabanlit/flowscore"><b>FlowScore AI</b></a> &nbsp;<sub>Research</sub><br/>
      Does bank transaction data predict loan default better than application data? On the public Berka dataset, transaction features beat application features by +0.16 to +0.23 AUROC across three model types, with leakage checks and bootstrap intervals.<br/>
      <sub>Python · CatBoost · FastAPI · Postgres</sub>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      🏢 <a href="https://github.com/pimcabanlit/ph-reit-analyzer"><b>PH REIT Analyst</b></a> &nbsp;<sub>Claude skill</sub><br/>
      Reads a Philippine REIT's 17-Q or 700-page 17-A and answers one question: is the dividend backed by real cash? Scripts do the math, every number has a page citation, and evals check the results.<br/>
      <sub>Python · Claude Skills · PDF extraction · Evals</sub>
    </td>
    <td valign="top" width="50%">
      🏠 <a href="https://github.com/pimcabanlit/kako"><b>Kako</b></a> &nbsp;<sub>In development · ContextCon 2026</sub><br/>
      A household financial planner that remembers what your family decided and why, so it can explain what to do now and how that differs from before.<br/>
      <sub>Python</sub>
    </td>
  </tr>
</table>

<img src="./assets/divider.svg" width="100%" alt="" />

<!-- ───────────────────────────  TECH STACK  ─────────────────────────── -->
<div id="stack"></div>

<h2 align="center">Tech Stack</h2>

<table align="center">
  <tr>
    <td align="center"><b>Languages</b></td>
    <td align="center"><img src="https://skillicons.dev/icons?i=py,ts,js&theme=dark" alt="Python, TypeScript, JavaScript" /></td>
  </tr>
  <tr>
    <td align="center"><b>AI</b></td>
    <td align="center">
      <img src="https://img.shields.io/badge/Microsoft%20Foundry-0078D4?style=flat-square&logoColor=white" alt="Microsoft Foundry" />
      <img src="https://img.shields.io/badge/Claude-CC785C?style=flat-square&logo=anthropic&logoColor=white" alt="Claude" />
      <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini" />
      <img src="https://img.shields.io/badge/MCP-12151C?style=flat-square&logoColor=white" alt="MCP" />
      <img src="https://img.shields.io/badge/CatBoost-FFCC00?style=flat-square&logoColor=black" alt="CatBoost" />
    </td>
  </tr>
  <tr>
    <td align="center"><b>Web</b></td>
    <td align="center"><img src="https://skillicons.dev/icons?i=react,nextjs,nodejs,fastapi&theme=dark" alt="React, Next.js, Node.js, FastAPI" /></td>
  </tr>
  <tr>
    <td align="center"><b>Cloud & Data</b></td>
    <td align="center"><img src="https://skillicons.dev/icons?i=azure,firebase,postgres,sqlite,docker&theme=dark" alt="Azure, Firebase, Postgres, SQLite, Docker" /></td>
  </tr>
  <tr>
    <td align="center"><b>Tools</b></td>
    <td align="center">
      <img src="https://skillicons.dev/icons?i=git,github,githubactions,vscode&theme=dark" alt="Git, GitHub, GitHub Actions, VS Code" />
      <img src="https://img.shields.io/badge/Claude%20Code-CC785C?style=flat-square&logo=anthropic&logoColor=white" alt="Claude Code" />
    </td>
  </tr>
</table>

<img src="./assets/divider.svg" width="100%" alt="" />

<!-- ──────────────────────────  GITHUB STATS  ────────────────────────── -->
<div id="stats"></div>

<h2 align="center">GitHub Activity</h2>

<div align="center">
  <img height="170" src="https://streak-stats.demolab.com/?user=pimcabanlit&theme=tokyonight&hide_border=true&background=12151C&stroke=2BB3A3&ring=F2A93B&fire=F2A93B&currStreakLabel=2BB3A3&sideLabels=F5EFE3&dates=9AA4B5" alt="Contribution streak" />
</div>

<br/>

<!-- Activity graph removed 2026-11-29: github-readme-activity-graph.vercel.app returns HTTP 402. -->

<!-- Snake: appears after .github/workflows/snake.yml has run once (Actions tab → "Generate snake" → Run workflow) -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/output/github-snake.svg" />
    <img alt="Contribution snake" src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/output/github-snake.svg" />
  </picture>
</div>

<!-- ─────────────────────────────  CONNECT  ──────────────────────────── -->
<!-- TODO: add your links, then remove this comment wrapper.
<img src="./assets/divider.svg" width="100%" alt="" />

<h2 align="center">Let's Connect</h2>

<div align="center">
  <a href="https://www.linkedin.com/in/YOUR-HANDLE"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://YOUR-SITE"><img src="https://img.shields.io/badge/Website-2BB3A3?style=for-the-badge&logoColor=white" alt="Website" /></a>
</div>
-->

<!-- ─────────────────────────────  FOOTER  ───────────────────────────── -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2BB3A3,50:4C8DF6,100:F2A93B&height=120&section=footer" width="100%" alt="" />

<p align="center"><sub>Layout inspired by <a href="https://github.com/StephenSook">StephenSook</a>'s profile.</sub></p>
