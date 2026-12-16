<div align="center">

<img src="assets/banner.svg" alt="Ujjwal Raj, DevOps and Cloud Engineer. Terminal intro next to a passing CI pipeline: push, lint, test, docker build and scan, deploy." width="100%">

<br>

<a href="https://ujjwalraj.in"><img src="https://img.shields.io/badge/Portfolio-ujjwalraj.in-58a6ff?style=for-the-badge&logo=astro&logoColor=white&labelColor=0d1117" alt="Portfolio: ujjwalraj.in"></a>
<a href="https://www.linkedin.com/in/ujjwalraj18"><img src="https://img.shields.io/badge/LinkedIn-Ujjwal_Raj-0a66c2?style=for-the-badge&labelColor=0d1117" alt="LinkedIn: Ujjwal Raj"></a>
<a href="https://github.com/Ujjwalraj1808"><img src="https://img.shields.io/badge/GitHub-Ujjwalraj1808-e6edf3?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117" alt="GitHub: Ujjwalraj1808"></a>

</div>

## About me

I'm an **MCA student** building and automating reliable **CI/CD pipelines**, containerising applications with Docker, and learning cloud engineering on AWS. I also research **resource waste in GitHub Actions workflows**. I'm working towards an **entry-level DevOps / Cloud engineering** role, and I'm open to MLOps work too.

```yaml
name: Ujjwal Raj
role: DevOps & Cloud Engineer
education: MCA, Galgotias (2025-27)
focus: [CI/CD, Docker, Kubernetes, GitOps, AWS]
research: GitHub Actions waste smells
location: Noida, India
open_to: DevOps, Cloud, MLOps (entry-level)
```

## Featured projects

| <a href="https://github.com/Ujjwalraj1808/workflowtrim"><b>WorkflowTrim</b></a> &nbsp; <sub>research · CI/CD optimisation · Python</sub> |
|:--|
| Finds and fixes **resource-waste smells in GitHub Actions workflows**: configurations that are valid but burn compute minutes for nothing, such as missing job timeouts, no cancellation of superseded pull-request runs, and missing dependency caches.<br><br>It checks workflows against a catalogue of **8 smells**, repairs the ones that are safe to fix automatically (with safety checks on every repaired file), and estimates savings from a repository's real run history. Evaluated on a dataset of **817 repositories** (99.8% contain at least one smell); the latest version makes **18,002 automatic repairs** on 9,128 workflow files, and every fully repaired file passes six automatic checks (207 tests). Version 1.4, in development on a public branch, adds a Docker image, a GitHub Action, SARIF output and experimental GitLab CI and Jenkins support (364 tests, CI on Python 3.10–3.13 and Windows). A research project with co-authors at Galgotias University; releases are archived on Zenodo.<br><br>[**Source code**](https://github.com/Ujjwalraj1808/workflowtrim) · [**Archived releases (DOI 10.5281/zenodo.23417009)**](https://doi.org/10.5281/zenodo.23417009)<br><br><img src="https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/GitHub_Actions-2088ff?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"> <img src="https://img.shields.io/badge/GitHub_REST_API-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub REST API"> <img src="https://img.shields.io/badge/Streamlit-ff4b4b?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"> <img src="https://img.shields.io/badge/License-MIT-3fb950?style=flat-square" alt="MIT license"> |

| <a href="https://github.com/Ujjwalraj1808/AI-Weather-Forecast-App"><b>AI Weather Forecast</b></a> &nbsp; <sub>FastAPI · Kubernetes · Argo CD · Terraform · Prometheus · CI/CD</sub> |
|:--|
| A containerised **FastAPI** weather app with a **scikit-learn "will it rain tomorrow?" model**. The random forest is trained on two years of Open-Meteo history for 12 cities and scored on later, held-out dates (ROC AUC 0.81); training refuses a model below the quality gate, the Docker build checks that the shipped model can be served, and a weekly workflow retrains it. Live data comes from WeatherAPI.com.<br><br>**Pipeline:** ruff → pytest (105 tests) → pip-audit → Docker build → Trivy scan → GHCR → Render, with SHA-pinned Actions and Dependabot. Prometheus metrics, rate limiting and caching included.<br><br>**Deploy:** a Helm chart (probes, resource limits, HPA, non-root read-only pod) is installed on a kind **Kubernetes** cluster by a CI job that must pass before the Render deploy. **Terraform** for AWS EC2 (VPC, IAM + SSM Parameter Store for the API key, IMDSv2, no SSH) was applied once: the app answered `/health` 138 s after `apply`, then everything was destroyed. State is kept in S3 with locking, and GitHub Actions runs `terraform plan` through **OIDC with no stored AWS keys**.<br><br>**GitOps:** **Argo CD** keeps a kind cluster equal to Git: in a drill, a manual change was undone in 4 s and a broken release was rolled back by `git revert` in 41 s.<br><br>**Monitoring and load:** Prometheus alerts with Alertmanager and a **Grafana** dashboard, tested in a failure drill. Under a **k6** load test the autoscaler went from 1 to 3 pods and median latency fell from 2.91 s to 0.42 s (one run each on a laptop; the 1 s p95 target was not met).<br><br>[**Live demo**](https://ai-weather-forecast-app.onrender.com) · [**Source code**](https://github.com/Ujjwalraj1808/AI-Weather-Forecast-App)<br><br><img src="https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"> <img src="https://img.shields.io/badge/scikit--learn-f7931e?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/Docker-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/GitHub_Actions-2088ff?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"> <img src="https://img.shields.io/badge/Kubernetes-326ce5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes"> <img src="https://img.shields.io/badge/Helm-0f1689?style=flat-square&logo=helm&logoColor=white" alt="Helm"> <img src="https://img.shields.io/badge/Terraform-7b42bc?style=flat-square&logo=terraform&logoColor=white" alt="Terraform"> <img src="https://img.shields.io/badge/Argo_CD-ef7b4d?style=flat-square&logo=argo&logoColor=white" alt="Argo CD"> <img src="https://img.shields.io/badge/Prometheus-e6522c?style=flat-square&logo=prometheus&logoColor=white" alt="Prometheus"> <img src="https://img.shields.io/badge/Grafana-f46800?style=flat-square&logo=grafana&logoColor=white" alt="Grafana"> <img src="https://img.shields.io/badge/k6-7d64ff?style=flat-square&logo=k6&logoColor=white" alt="k6"> <img src="https://img.shields.io/badge/AWS-232f3e?style=flat-square&logo=amazonwebservices&logoColor=white" alt="AWS"> <img src="https://img.shields.io/badge/Render-46e3b7?style=flat-square&logo=render&logoColor=black" alt="Render"> |

| <a href="https://github.com/Ujjwalraj1808/devops-copilot"><b>DevOps Copilot</b></a> &nbsp; <sub>RAG · LLM · FastAPI · Docker</sub> |
|:--|
| A **docs-grounded DevOps assistant**: it answers GitHub Actions and Docker questions from the official documentation and checks every `[n]` citation. Retrieval is **hybrid** (ChromaDB vectors + BM25, merged with reciprocal rank fusion) over 2,221 chunks from 497 official doc pages. Paste a workflow and it runs **actionlint + WorkflowTrim** and proposes a repair diff.<br><br>**LLM failover:** Gemini → Groq → Ollama, switching only before the first token, with a cool-down for a failed provider and Flash-Lite fallbacks for the free Gemini quota. While Gemini was failing, measured answer time fell from 176 s to 33–78 s, and to 4 s once the failed provider is on cool-down.<br><br>**Pipeline:** ruff + mypy + actionlint → pytest (263 tests, 87.9% coverage) → pip-audit → multi-stage Docker build + smoke test → Trivy scan, with SHA-pinned Actions. Image 880 → 638 MB, 0 fixable HIGH/CRITICAL CVEs.<br><br>[**Source code**](https://github.com/Ujjwalraj1808/devops-copilot)<br><br><img src="https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"> <img src="https://img.shields.io/badge/Gemini-8e75b2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini"> <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama"> <img src="https://img.shields.io/badge/Docker-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/GitHub_Actions-2088ff?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"> |

| <a href="https://github.com/Ujjwalraj1808/portfolio"><b>Portfolio website</b></a> &nbsp; <sub>Astro · Docker · Cloudflare Pages</sub> |
|:--|
| My personal site, [**ujjwalraj.in**](https://ujjwalraj.in): a static **Astro + Tailwind CSS** site with all content in one data file, containerised with Docker and nginx, and served from Cloudflare Pages.<br><br>Its GitHub Actions pipeline runs lint, tests, a link check and **Lighthouse CI gates** on every pull request, deploys on push to `main`, and rebuilds daily to refresh GitHub data. It also includes an "Ask about Ujjwal" assistant running in a Cloudflare Pages Function.<br><br>[**Visit the site**](https://ujjwalraj.in) · [**Source code**](https://github.com/Ujjwalraj1808/portfolio)<br><br><img src="https://img.shields.io/badge/Astro-ff5d01?style=flat-square&logo=astro&logoColor=white" alt="Astro"> <img src="https://img.shields.io/badge/Tailwind_CSS-06b6d4?style=flat-square&logo=tailwindcss&logoColor=white" alt="Tailwind CSS"> <img src="https://img.shields.io/badge/TypeScript-3178c6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript"> <img src="https://img.shields.io/badge/Docker-2496ed?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/Cloudflare_Pages-f38020?style=flat-square&logo=cloudflare&logoColor=white" alt="Cloudflare Pages"> |

## Tech stack

<p><b>DevOps &amp; Cloud</b><br>
<img src="https://skillicons.dev/icons?i=linux,git,github,githubactions,docker,kubernetes,terraform,aws,prometheus,grafana,bash&theme=dark" alt="Linux, Git, GitHub, GitHub Actions, Docker, Kubernetes, Terraform, AWS, Prometheus, Grafana, Bash"></p>

<p><b>Programming</b><br>
<img src="https://skillicons.dev/icons?i=python,java,c,cpp&theme=dark" alt="Python, Java, C, C++"></p>

<p><b>AI / ML</b><br>
<img src="https://skillicons.dev/icons?i=tensorflow,sklearn&theme=dark" alt="TensorFlow, scikit-learn"><br>
<img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas"> <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy"></p>

<p><b>Web &amp; APIs</b><br>
<img src="https://skillicons.dev/icons?i=fastapi,astro,ts,tailwind,cloudflare&theme=dark" alt="FastAPI, Astro, TypeScript, Tailwind CSS, Cloudflare"></p>

<p><b>Tools</b><br>
<img src="https://skillicons.dev/icons?i=vscode,idea&theme=dark" alt="VS Code, IntelliJ IDEA"></p>

<sub>Also: SQL, REST API integration, LLM integration, prompt engineering, data structures and algorithms, OOP. Skills as listed on <a href="https://ujjwalraj.in">ujjwalraj.in</a>.</sub>

## Experience, education and certifications

| Where | What |
|:--|:--|
| **Student Researcher (CI/CD and DevOps)** | Galgotias University, Greater Noida · Sep 2026 – present. Research on resource waste in GitHub Actions workflows with co-authors; built WorkflowTrim, the open-source tool behind the study. |
| **Google AI-ML Virtual Intern** | AICTE – EduSkills Virtual Internship Program · Jun – Aug 2026. TensorFlow neural networks and CNNs, object detection with TensorFlow Lite, on-device image search. |
| **MCA** | Galgotias University · 2025 – 2027 (expected) |
| **BCA** | Chitkara University, Rajpura · 2021 – 2024 · CGPA 8.4 |
| **Certifications** | AWS Academy Machine Learning Foundations · CompTIA Linux+: Securing Linux (Skillsoft) · Oracle Database Foundations · AI For All (Intel & CBSE) |

## GitHub activity

<div align="center">

<img src="assets/stats.svg" alt="GitHub overview: contributions, commits, pull requests, issues, public repositories, stars and a language breakdown of my own repositories." width="100%">

<br>

<img src="assets/activity.svg" alt="Contribution heatmap for the last year with current and longest streaks." width="100%">

</div>

<sub>Generated from the GitHub API by [`scripts/generate_stats.py`](scripts/generate_stats.py) and refreshed daily by a [GitHub Actions workflow](.github/workflows/update-stats.yml). No third-party stats service involved.</sub>

## Let's connect

I'm looking for **entry-level DevOps, Cloud and MLOps roles**. The quickest way to see how I work is through the projects above; the best way to reach me is LinkedIn.

<div align="center">

<a href="https://ujjwalraj.in"><img src="https://img.shields.io/badge/Portfolio-ujjwalraj.in-58a6ff?style=for-the-badge&logo=astro&logoColor=white&labelColor=0d1117" alt="Portfolio: ujjwalraj.in"></a>
<a href="https://www.linkedin.com/in/ujjwalraj18"><img src="https://img.shields.io/badge/LinkedIn-Ujjwal_Raj-0a66c2?style=for-the-badge&labelColor=0d1117" alt="LinkedIn: Ujjwal Raj"></a>
<a href="https://github.com/Ujjwalraj1808"><img src="https://img.shields.io/badge/GitHub-Ujjwalraj1808-e6edf3?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117" alt="GitHub: Ujjwalraj1808"></a>

</div>
