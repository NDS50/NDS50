<a id="top"></a>
<img src="assets/banner.svg?v=2" width="100%" alt="Pixel-art desk at night with my name, a laptop, and a potted plant that grows with my GitHub activity">

<h6 align="center">
  <a href="#projects">Projects</a> &nbsp;·&nbsp;
  <a href="#building-next">Building next</a> &nbsp;·&nbsp;
  <a href="#a-year-of-commits">A year of commits</a> &nbsp;·&nbsp;
  <a href="#play">Play</a>
</h6>

I'm Naushad, a software developer focused on machine learning and computer vision, with a full-stack background in Python, FastAPI and React. I build end-to-end pipelines that take noisy real-world input, such as video, scanned documents and biological sequences, and turn it into decisions you can rely on. Recent work covers pose-based exercise analysis with LSTMs, offline OCR verification, dynamic-programming sequence alignment and quantum circuits run on IBM hardware.

## Projects

<p align="center">
<a href="https://github.com/NDS50/FitPoseAI"><img src="assets/tile-fitpose.svg" width="32%" alt="FitPoseAI"></a>
<a href="https://github.com/NDS50/mosip-ocr-system"><img src="assets/tile-mosip.svg" width="32%" alt="MOSIP Decode"></a>
<a href="https://github.com/NDS50/DNA_Sequence_Aligner-"><img src="assets/tile-dna.svg" width="32%" alt="DNA Sequence Aligner"></a>
<a href="https://github.com/NDS50/quantum-pharma-simulation"><img src="assets/tile-quantum.svg" width="32%" alt="Entanglement to VQE"></a>
<a href="https://github.com/NDS50/PlantSense"><img src="assets/tile-plant.svg" width="32%" alt="PlantSense"></a>
</p>

<details>
<summary><b>Technical details</b></summary>
<br>

| | |
|:--|:--|
| **[FitPoseAI](https://github.com/NDS50/FitPoseAI)** | Exercise form classification from video. MediaPipe pose estimation (33 keypoints) feeds a 161-dimensional per-frame feature vector of joint angles and segment features into an LSTM sequence classifier. 97.3% train and 81.3% validation accuracy, 0.90 validation AUC; current work targets the generalization gap. |
| **[MOSIP Decode](https://github.com/NDS50/mosip-ocr-system)** | Privacy-first identity verification. Offline OCR with spatial, rule-based field extraction and per-field fuzzy matching with confidence scores. FastAPI backend, CPU-only, zero network calls. |
| **[DNA Sequence Aligner](https://github.com/NDS50/DNA_Sequence_Aligner-)** | Needleman-Wunsch global alignment implemented as NumPy dynamic programming with traceback reconstruction and Seaborn heatmaps of the scoring matrix. Streamlit UI with FASTA upload. |
| **[Entanglement to VQE](https://github.com/NDS50/quantum-pharma-simulation)** | Bell-state circuits on Qiskit 1.x (Primitives V2), executed on IBM Quantum hardware through qiskit-ibm-runtime. Noise characterization against ideal statevectors, CHSH verification, and a VQE bridge to the H₂ ground-state energy. |
| **[PlantSense](https://github.com/NDS50/PlantSense)** | React 19 and Recharts dashboard that makes irrigation decisions from soil moisture, VPD and rain forecasts, with per-species thresholds and an explainable decision log. Sensor feed is simulated for now. |

</details>

## Building next

<a href="https://github.com/NDS50/NDS50/issues?q=label%3Aroadmap"><img src="assets/roadmap.svg" width="100%" alt="Roadmap board drawn from this repo's issues"></a>

<sub>Each card is an issue in this repo. Give the one you want first a thumbs-up and it moves up the column.</sub>

## A year of commits

<img src="assets/helix.svg" width="100%" alt="A year of contributions wound into a DNA helix, one rung per week">

<sub>Redrawn every night from my contribution calendar. One rung per week, one turn per quarter, greener means busier.</sub>

## Play

<img src="assets/game.svg" width="100%" alt="The latest move in the DNA chain">

<sub>Every visitor's DNA is aligned against the previous visitor's with the same algorithm as my aligner. <a href="https://github.com/NDS50/NDS50/issues/new?title=align%3A%20GATTACA&body=Swap%20GATTACA%20for%20any%204%20to%2024%20letters%20of%20A%2C%20C%2C%20G%2C%20T%20and%20submit.">Add yours</a>, and a bot replies with the alignment.</sub>

<br><br>

<a href="https://www.linkedin.com/in/naushad-siddiqui-nds50"><img src="assets/footer.svg" width="100%" alt="Thanks for reading. Press start to say hi on LinkedIn."></a>
