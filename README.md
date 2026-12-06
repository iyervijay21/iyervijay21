<h1 align="center">Vijay Iyer</h1>

<p align="center">
  <b>Software Developer · Agentic AI</b> · Building AI agents that understand and act on the physical world
  <br>
  Heidelberg, Germany
</p>

<p align="center">
  <a href="https://iyervijay21.github.io/Vijay_Portfolio/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-iyervijay21.github.io-7c3aed"></a>
  <a href="https://www.linkedin.com/in/iyer-vijay/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-iyer--vijay-0077B5?logo=linkedin&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/iyer-vijay/"><img alt="Resume on request via LinkedIn" src="https://img.shields.io/badge/Resume-on%20request%20via%20LinkedIn-16a34a?logo=readdotcv&logoColor=white"></a>
</p>

---

## What I do

I build AI agents that work on real-world data: tracking systems, sensors and
video. The part I care about most is the layer between the model and the world:
the tools an agent can call, the data those tools are allowed to see, and the
checks that tell you whether an answer can be trusted.

Most recently at [Flowcate](https://flowcate.com), whose DeepHub® platform tracks
people, vehicles and goods in real time on factory floors, I worked from the
data platform up to the agents on top of it:

| System | What it does |
| --- | --- |
| **MCP analytics tools** | Spatial analytics (near-miss collisions, speed violations, dwell and trip times) exposed as MCP tools behind an authenticated gateway, so agents answer from live fleet data instead of guessing |
| **Agent skills** | Reusable playbooks the agents load on demand, turning operator questions in plain language into tool calls and reports |
| **Compliance agent** | A scheduled agent that writes the daily forklift safety report, renders it as a PDF and emails it to operators |
| **Platform and analytics** | Real-time spatial and sensor processing in the DeepHub® core, a tested Cisco data connector, TimescaleDB analytics and Grafana fleet dashboards |

Before that: deepfake detection research at FZI (Master's thesis, grade 1.0) and
nearly three years of applied ML at TecoLab, from explainable forensic CNNs to
TinyML on earables.

---

## Stack

**Agents & LLMs**
![MCP](https://img.shields.io/badge/Model%20Context%20Protocol-7c3aed)
![Pydantic AI](https://img.shields.io/badge/Pydantic%20AI-E92063?logo=pydantic&logoColor=white)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-0ea5e9)
![RAG](https://img.shields.io/badge/RAG-8E44AD)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?logo=huggingface&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)

**ML & vision**
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?logo=tensorflow&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikit-learn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)

**Data & infrastructure**
![TimescaleDB](https://img.shields.io/badge/TimescaleDB-FDB515?logo=timescale&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-4169E1?logo=postgresql&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonwebservices&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)

<details>
<summary><b>Embedded and web foundations</b></summary>

<br>

![C++](https://img.shields.io/badge/C++-00599C?logo=cplusplus&logoColor=white)
![Qt](https://img.shields.io/badge/Qt-41CD52?logo=qt&logoColor=white)
![ESP32](https://img.shields.io/badge/ESP32-E7352C?logo=espressif&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-00878F?logo=arduino&logoColor=white)
![TFLite Micro](https://img.shields.io/badge/TFLite%20Micro-FF6F00?logo=tensorflow&logoColor=white)
![MATLAB](https://img.shields.io/badge/MATLAB-0076A8)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=node.js&logoColor=white)

</details>

---

## Languages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/languages-dark.svg">
  <img alt="Language breakdown across public repositories" src="./assets/languages-light.svg" width="480">
</picture>

---

## Selected work

| Repository | What it is |
| --- | --- |
| [**floorpilot**](https://github.com/iyervijay21/floorpilot) | Ask a warehouse floor what happened. Router, analyst, writer and checker agents pick a skill, query an MCP server of spatial analytics over forklift and people positions, and send a PDF safety report in which every number is checked against the tool results |
| [**scholaragent**](https://github.com/iyervijay21/scholaragent) | Multi-agent research assistant. Planner, searcher, reader, writer and verifier agents work through MCP tools and load skills on demand; the verifier checks every claim against its source passage |
| [**reviewcrew**](https://github.com/iyervijay21/reviewcrew) | Pull-request reviewer. Security, correctness and style agents with MCP tools and sandboxed test runs; a judge keeps only findings backed by a failing test, a linter rule or the code itself |
| [**deepfake-detection**](https://github.com/iyervijay21/deepfake-detection) | Spots deepfakes by checking for a real pulse: rPPG signals from 14 facial regions become heatmaps for a CNN + Vision Transformer fusion model. Master's thesis, FZI |
| [**lidar-autonomous-car**](https://github.com/iyervijay21/lidar-autonomous-car) | Vision Transformer over voxelized 3D LiDAR, a planner and Arduino motor control. 99.5% obstacle F1 on held-out synthetic scenes |
| [**car-accident-alert-system**](https://github.com/iyervijay21/car-accident-alert-system) | ESP32 crash detection with an INT8 LSTM on TensorFlow Lite Micro, a 10 s cancel window, then SMS and email with the GPS position |
| [**camcussion**](https://github.com/iyervijay21/camcussion) | Webcam eye tracking for concussion screening: measures how well the gaze follows a moving target |

---

## Experience

| Period | Role |
| --- | --- |
| Jan 2026 – Oct 2026 | **Junior Software Developer** · Flowcate GmbH, Heidelberg<br><sub>MCP-based agents and skills over real-time location data, DeepHub® platform core, TimescaleDB and Grafana analytics</sub> |
| Sept 2025 – Dec 2025 | **Research Assistant** · FZI Forschungszentrum Informatik<br><sub>Generative video (GANs, diffusion) and more robust deepfake detection, following my Master's thesis (1.0)</sub> |
| Mar 2023 – Dec 2025 | **Research Assistant** · TecoLab, KIT<br><sub>Explainable CNNs for print forensics (80% less manual effort), TinyML on the OpenEarable, predictive maintenance models</sub> |
| Mar 2023 – May 2023 | **Working Student** · Access@KIT |
| Feb 2022 – Apr 2022 | **Associate Software Engineer** · Accenture India |
| Jan 2020 – May 2020 | **Web Development Intern** · Accur Digitus |

**M.Sc. Electrical Engineering and Information Technology**, Karlsruhe Institute of Technology<br>
**B.Eng. Electronics Engineering**, University of Mumbai

---

<p align="center">
  <b>Open to roles in agentic AI, applied ML and computer vision.</b>
  <br>
  <a href="https://iyervijay21.github.io/Vijay_Portfolio/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/iyer-vijay/">LinkedIn</a>
</p>
