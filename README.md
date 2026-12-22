<div align="center">

<img src="assets/banner.svg" alt="Ujjwal Raj, DevOps and Cloud Engineer. Terminal intro next to a passing CI pipeline: push, lint, test, docker build and scan, deploy." width="100%">

<br>

<a href="https://ujjwalraj.in"><img src="https://img.shields.io/badge/Portfolio-ujjwalraj.in-58a6ff?style=for-the-badge&logo=astro&logoColor=white&labelColor=0d1117" alt="Portfolio: ujjwalraj.in"></a>
<a href="https://www.linkedin.com/in/ujjwalraj18"><img src="https://img.shields.io/badge/LinkedIn-Ujjwal_Raj-0a66c2?style=for-the-badge&labelColor=0d1117" alt="LinkedIn: Ujjwal Raj"></a>

</div>

## About me

**MCA student** at Galgotias University who builds CI/CD pipelines, deploys containers with Kubernetes and Terraform, and researches wasted compute in GitHub Actions.

**Open to entry-level DevOps, Cloud, SRE and MLOps roles. Available to join immediately (full-time or internship).**

## Featured projects

### [WorkflowTrim](https://github.com/Ujjwalraj1808/workflowtrim)
CI workflows that are valid can still waste compute minutes. WorkflowTrim finds those patterns and safely repairs them.
- Studied **817 repositories**: 99.8% had at least one smell; precision 0.80 and recall 0.99 against two human annotators
- **18,002 automatic repairs** on 9,128 workflow files with the latest code
- **364 tests** and CI on Python 3.10–3.13 and Windows (v1.4, development branch)

[Code](https://github.com/Ujjwalraj1808/workflowtrim) · [DOI](https://doi.org/10.5281/zenodo.23417009) · [Live demo](https://workflowtrim.streamlit.app)

### [AI Weather Forecast App](https://github.com/Ujjwalraj1808/AI-Weather-Forecast-App)
A rain-prediction model (FastAPI, scikit-learn) run like a production service: Docker, Kubernetes, Argo CD, Terraform on AWS.
- A broken release was rolled back by `git revert` in **41 s** (Argo CD drill)
- App healthy **138 s** after `terraform apply`; CI plans through GitHub OIDC with no stored AWS keys
- Under k6 load, autoscaling went from 1 to 3 pods and median latency fell from **2.91 s to 0.42 s** (one run each on a laptop; the 1 s p95 target was not met)

[Code](https://github.com/Ujjwalraj1808/AI-Weather-Forecast-App) · [Live demo](https://ai-weather-forecast-app.onrender.com)

### [DevOps Copilot](https://github.com/Ujjwalraj1808/devops-copilot)
An assistant that answers GitHub Actions and Docker questions from the official docs and reviews your CI workflows.
- Hybrid RAG over **497 doc pages** with every citation checked
- LLM failover cut answer time during a Gemini outage from **176 s to 4 s** once the failed provider was on cool-down
- **263 tests** (87.9% coverage); Docker image reduced from 880 to 638 MB

[Code](https://github.com/Ujjwalraj1808/devops-copilot)

### [Portfolio website](https://github.com/Ujjwalraj1808/portfolio)
My site with an AI assistant: Astro on Cloudflare Pages, checked by GitHub Actions and Lighthouse CI on every pull request.

[Visit](https://ujjwalraj.in) · [Code](https://github.com/Ujjwalraj1808/portfolio)

## Open source

- **[Trendyol/kafka-konsumer #216](https://github.com/Trendyol/kafka-konsumer/pull/216)** (merged): cancels the old integration-test run when a new commit is pushed to a pull request
- **[maboloshi/github-chinese #884](https://github.com/maboloshi/github-chinese/pull/884)** (merged): stopped the browser extension from being built twice for the same commit
- **[OpenAPITools/openapi-generator #26082](https://github.com/OpenAPITools/openapi-generator/pull/26082)** (merged): stopped a Java Dubbo sample workflow from running twice per commit

## Tech stack

<p><img src="https://skillicons.dev/icons?i=linux,git,githubactions,docker,kubernetes,terraform,aws,prometheus,grafana,bash,python&theme=dark" alt="Linux, Git, GitHub Actions, Docker, Kubernetes, Terraform, AWS, Prometheus, Grafana, Bash, Python"><br>
<img src="https://img.shields.io/badge/Helm-0f1689?style=flat-square&logo=helm&logoColor=white" alt="Helm"> <img src="https://img.shields.io/badge/Argo_CD-ef7b4d?style=flat-square&logo=argo&logoColor=white" alt="Argo CD"></p>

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
