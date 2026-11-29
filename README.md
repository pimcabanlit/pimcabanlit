<!--
  Profile README for github.com/pimcabanlit, styled after pim-cabanlit.vercel.app.
  Images live in assets/ in two versions: *-dark.svg (night, the site's default) and
  *-light.svg (paper). Rebuild them with: python tools/build_assets.py
-->

<a href="https://pim-cabanlit.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/hero-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/hero-light.svg" width="100%" alt="I work with data and AI to solve problems and build useful things. Grand Prize, Inside the Game Hackathon, Microsoft × Premier League." />
  </picture>
</a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/band-dark.svg" />
  <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/band-light.svg" width="100%" alt="Things I’m building ✳ Things I’m learning ✳ Ideas I’m still figuring out" />
</picture>

<p align="center">
  <sub><a href="#about">About</a> &nbsp;/&nbsp; <a href="#featured">Featured build</a> &nbsp;/&nbsp; <a href="#builds">More builds</a> &nbsp;/&nbsp; <a href="#notes">Notes</a> &nbsp;/&nbsp; <a href="#stack">Stack</a> &nbsp;/&nbsp; <a href="#elsewhere">Elsewhere</a></sub>
</p>

<br/>

<!-- ─────────────────────────────  (01) ABOUT  ───────────────────────────── -->
<div id="about"></div>
<a href="https://pim-cabanlit.vercel.app/about">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-about-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-about-light.svg" width="100%" alt="About (01)" />
  </picture>
</a>

### I’m Pim. I’m curious about how things work, especially where data, technology and people meet.

I usually learn by trying things, building them, and writing down what I find. I work across AI, data and analytics, after starting out in accounting and moving through consulting. Most of that work is the same job in different clothes: take a messy problem, make sense of it, and turn it into something practical.

- **Start with the problem.** Before the technology, before the output.
- **Keep it practical.** Technology that solves a real problem, and that people can actually use.
- **Let the model write the words and the code check the numbers.** Every build below works this way.

<br/>

<!-- ─────────────────────────  (02) FEATURED BUILD  ───────────────────────── -->
<div id="featured"></div>
<a href="https://pim-cabanlit.vercel.app/projects/pitch-ledger">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-featured-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-featured-light.svg" width="100%" alt="Featured build (02). Read the write-up." />
  </picture>
</a>

### [Pitch Ledger](https://github.com/pimcabanlit/pitch-ledger)

**Grand Prize, First Place** · [Inside the Game: Developer Hackathon](https://techcommunity.microsoft.com/blog/azure-events/announcing-the-inside-the-game-developer-hackathon-winners/4574639), presented by Microsoft and the Premier League

A multi-agent system on Azure that turns football match events into audited, personalized insights, where a model writes the words and code checks every number. An Explainer agent drafts each insight, and an Auditor agent checks every figure in it and can send it back or block it before anyone sees it.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/pitch-ledger-flow-dark.svg" />
  <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/pitch-ledger-flow-light.svg" width="100%" alt="How Pitch Ledger works: match events, stats engine, Explainer agent, Auditor agent, producer, ledger. The Auditor sends a draft back when a figure is wrong." />
</picture>

- **Synthetic matches** between six fictional clubs, with 1 Hz tracking for all 22 players, and planted scenarios (a late collapse, a switch to a high press) so I know in advance what the system *should* notice.
- **Five agents** on Microsoft Agent Framework and Foundry. They get numbers from read-only stats tools over MCP, never from memory, and write for five audience modes in English, Spanish and Filipino.
- **The insight ledger** stores every insight, audit, approval and overlay as a record.
- **Keyless on Azure**: Container Apps with one managed identity and no stored secrets, scaling to zero when idle.

[**Try the Studio**](https://pitch-ledger-studio.wonderfulglacier-20c22b76.eastus.azurecontainerapps.io/) &nbsp;/&nbsp; [**Read the code**](https://github.com/pimcabanlit/pitch-ledger) &nbsp;/&nbsp; [**Read the write-up**](https://pim-cabanlit.vercel.app/projects/pitch-ledger) &nbsp;/&nbsp; [**What building it taught me**](https://pim-cabanlit.vercel.app/notes/the-best-era-to-be-a-builder)

<sub>Python · Microsoft Foundry · Agent Framework · Azure Event Hubs · Azure Data Explorer · Container Apps · MCP · Next.js</sub>

<br/>

<!-- ──────────────────────────  (03) MORE BUILDS  ─────────────────────────── -->
<div id="builds"></div>
<a href="https://pim-cabanlit.vercel.app/projects">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-builds-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-builds-light.svg" width="100%" alt="More builds (03). All projects." />
  </picture>
</a>

<table>
  <tr>
    <td valign="top" width="50%">
      <sub>IN PROGRESS</sub><br/>
      <a href="https://pim-cabanlit.vercel.app/projects/the-t3-project"><b>The T3 Project</b></a><br/>
      A personal training app that brings together my Garmin runs, training plan, nutrition targets and recovery, with an AI coach that can read all of it.
    </td>
    <td valign="top" width="50%">
      <sub>#BUILDHYBRIDAI 2026</sub><br/>
      <a href="https://github.com/pimcabanlit/babala"><b>Babala</b></a><br/>
      Typhoon alerts that still work when the signal drops. Gemini Nano drafts on the laptop, code checks every figure against the official bulletin, an officer approves, and residents open the alert offline.
      <a href="https://babala-hybrid.web.app">Live</a> / <a href="https://youtu.be/bqo5J4z8dFM">Demo video</a>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <sub>RESEARCH</sub><br/>
      <a href="https://github.com/pimcabanlit/flowscore"><b>FlowScore AI</b></a><br/>
      Does bank transaction data predict loan default better than application data? On the public Berka dataset, transaction features beat application features by +0.16 to +0.23 AUROC across three model types.
    </td>
    <td valign="top" width="50%">
      <sub>CLAUDE SKILL</sub><br/>
      <a href="https://github.com/pimcabanlit/ph-reit-analyzer"><b>PH REIT Analyst</b></a><br/>
      Reads a Philippine REIT's 17-Q or 700-page 17-A and answers one question: is the dividend backed by real cash? Scripts do the math, and every number has a page citation.
    </td>
  </tr>
</table>

<sub>Also in progress: <a href="https://github.com/pimcabanlit/kako">Kako</a>, a household financial planner that remembers what your family decided and why.</sub>

<br/>

<!-- ─────────────────────────────  (04) NOTES  ───────────────────────────── -->
<div id="notes"></div>
<a href="https://pim-cabanlit.vercel.app/notes">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-notes-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-notes-light.svg" width="100%" alt="Notes (04). The notebook." />
  </picture>
</a>

<table>
  <tr>
    <td valign="top" width="120"><sub>18 NOV 2026</sub></td>
    <td><a href="https://pim-cabanlit.vercel.app/notes/the-best-era-to-be-a-builder"><b>The best era to be a builder</b></a><br/>What building for Microsoft and the Premier League's Inside the Game hackathon taught me about working with AI.</td>
  </tr>
  <tr>
    <td valign="top"><sub>21 OCT 2026</sub></td>
    <td><a href="https://pim-cabanlit.vercel.app/notes/setting-up-ai-code-review"><b>Setting up AI code review on a GitHub repo</b></a><br/>Every pull request to main now gets an automatic review from Claude. This is the setup, written down so I don't have to work it out twice.</td>
  </tr>
  <tr>
    <td valign="top"><sub>08 OCT 2026</sub></td>
    <td><a href="https://pim-cabanlit.vercel.app/notes/how-i-automated-a-finance-workflow"><b>How I automated a finance workflow without building an app</b></a><br/>What happened when I turned a recurring financial analysis into a Claude skill.</td>
  </tr>
</table>

<br/>

<!-- ─────────────────────────────  (05) STACK  ───────────────────────────── -->
<div id="stack"></div>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-stack-dark.svg" />
  <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-stack-light.svg" width="100%" alt="Stack (05)" />
</picture>

<!-- Icons from skillicons.dev, light or dark to match the viewer's theme; badges from shields.io. -->
<table align="center" width="100%">
  <tr>
    <td align="center" width="22%"><b>AI / ML</b></td>
    <td align="center">
      <img src="https://img.shields.io/badge/Microsoft%20Foundry-0078D4?style=flat-square&logoColor=white" alt="Microsoft Foundry" />
      <img src="https://img.shields.io/badge/Agent%20Framework-5C2D91?style=flat-square&logoColor=white" alt="Microsoft Agent Framework" />
      <img src="https://img.shields.io/badge/Claude-CC785C?style=flat-square&logo=anthropic&logoColor=white" alt="Claude" />
      <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini" />
      <img src="https://img.shields.io/badge/MCP-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol" />
      <img src="https://img.shields.io/badge/CatBoost-FFCC00?style=flat-square&logoColor=black" alt="CatBoost" />
    </td>
  </tr>
  <tr>
    <td align="center"><b>Languages</b></td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,ts,js&theme=dark" />
        <img src="https://skillicons.dev/icons?i=py,ts,js&theme=light" alt="Python, TypeScript, JavaScript" />
      </picture>
    </td>
  </tr>
  <tr>
    <td align="center"><b>Web</b></td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=astro,nextjs,react,nodejs,fastapi&theme=dark" />
        <img src="https://skillicons.dev/icons?i=astro,nextjs,react,nodejs,fastapi&theme=light" alt="Astro, Next.js, React, Node.js, FastAPI" />
      </picture>
    </td>
  </tr>
  <tr>
    <td align="center"><b>Data / Cloud</b></td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=azure,firebase,postgres,sqlite,docker&theme=dark" />
        <img src="https://skillicons.dev/icons?i=azure,firebase,postgres,sqlite,docker&theme=light" alt="Azure, Firebase, Postgres, SQLite, Docker" />
      </picture>
      <br/>
      <img src="https://img.shields.io/badge/Azure%20Data%20Explorer-0078D4?style=flat-square&logoColor=white" alt="Azure Data Explorer" />
      <img src="https://img.shields.io/badge/Event%20Hubs-0078D4?style=flat-square&logoColor=white" alt="Azure Event Hubs" />
      <img src="https://img.shields.io/badge/Container%20Apps-0078D4?style=flat-square&logoColor=white" alt="Azure Container Apps" />
    </td>
  </tr>
  <tr>
    <td align="center"><b>Tools</b></td>
    <td align="center">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=git,github,githubactions,vscode&theme=dark" />
        <img src="https://skillicons.dev/icons?i=git,github,githubactions,vscode&theme=light" alt="Git, GitHub, GitHub Actions, VS Code" />
      </picture>
      <img src="https://img.shields.io/badge/Claude%20Code-CC785C?style=flat-square&logo=claude&logoColor=white" alt="Claude Code" />
    </td>
  </tr>
</table>

<br/>

<!-- ────────────────────────────  (06) ACTIVITY  ─────────────────────────── -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-activity-dark.svg" />
  <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-activity-light.svg" width="100%" alt="Activity (06)" />
</picture>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=pimcabanlit&hide_border=true&background=07080C&stroke=252731&ring=FF5B2E&fire=FF5B2E&currStreakNum=F2EFE7&sideNums=F2EFE7&currStreakLabel=FF5B2E&sideLabels=8F8D86&dates=8F8D86" />
    <img height="170" src="https://streak-stats.demolab.com/?user=pimcabanlit&hide_border=true&background=F3F0E8&stroke=D2CEC2&ring=D13A0F&fire=D13A0F&currStreakNum=0A0B10&sideNums=0A0B10&currStreakLabel=D13A0F&sideLabels=63646B&dates=63646B" alt="Contribution streak" />
  </picture>
  <br/><br/>
  <!-- The snake is drawn once a day by .github/workflows/snake.yml -->
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/output/github-snake-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/output/github-snake.svg" alt="Contribution graph being eaten by a snake" />
  </picture>
</div>

<br/>

<!-- ───────────────────────────  (07) ELSEWHERE  ─────────────────────────── -->
<div id="elsewhere"></div>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-elsewhere-dark.svg" />
  <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/head-elsewhere-light.svg" width="100%" alt="Elsewhere (07)" />
</picture>

<a href="https://www.linkedin.com/in/ephraim-cabanlit-840629212">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/elsewhere-linkedin-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/elsewhere-linkedin-light.svg" width="100%" alt="LinkedIn, the formal version" />
  </picture>
</a>
<a href="https://pim-cabanlit.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/elsewhere-website-dark.svg" />
    <img src="https://raw.githubusercontent.com/pimcabanlit/pimcabanlit/main/assets/elsewhere-website-light.svg" width="100%" alt="Website: pim-cabanlit.vercel.app" />
  </picture>
</a>

<br/>

<p align="center"><sub>Styled after <a href="https://pim-cabanlit.vercel.app">pim-cabanlit.vercel.app</a> · layout idea from <a href="https://github.com/StephenSook">StephenSook</a></sub></p>
