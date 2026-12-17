# Paper discovery — 2026-12-17

**131 for review** · 119 relevant · 12 potentially relevant

This scan covers January 1, 2024 through December 17, 2026. The first 31 entries focus on animal shape, pose and motion. Rows 32–119 cover methods, datasets and comparisons across the survey. Rows 120–131 describe possible transfers and their limits.

**Suggested starting points**

For single-image reconstruction, see [AnimalLift](https://arxiv.org/abs/2609.09513) (1). For skeleton construction and text-driven animation, see [RigAnything](https://arxiv.org/abs/2502.09615) (32) and [AnimaX](https://arxiv.org/abs/2506.19851) (51). For agents working on existing assets, see [WorldSmith](https://arxiv.org/abs/2611.38609) (60) and [ArtiMo](https://arxiv.org/abs/2608.20699) (92).

**Jump to the notes**

- [1–15 · Animal shape and pose](#animal-shape-and-pose)
- [16–31 · Animal motion and animation](#animal-motion-and-animation)
- [32–49 · Rigging and skinning](#rigging-and-skinning)
- [50–59 · Animation and motion transfer](#animation-and-motion-transfer)
- [60–82 · 3D modeling and reconstruction](#3d-modeling-and-reconstruction)
- [83–91 · Geometry editing](#geometry-editing)
- [92–106 · Articulated and deformable assets](#articulated-and-deformable-assets)
- [107–119 · Evaluation, datasets and surveys](#evaluation-datasets-and-surveys)
- [120–131 · Methods with potential for transfer](#methods-with-potential-for-transfer)

<details>
<summary>Which 42 candidates appear in Awesome Agentic Graphics?</summary>

Each paper appears once below, even when it also came up in a keyword search or a recommendation. The links point to the [repository revision reviewed](https://github.com/AgenticGraphics/Awesome-Agentic-Graphics/tree/8420af7eb21afdd7aafde31a84efd7e8f26f2ad6).

- [Main list](https://github.com/AgenticGraphics/Awesome-Agentic-Graphics/tree/8420af7eb21afdd7aafde31a84efd7e8f26f2ad6#papers) (18) — rows 64–70, 77, 79, 83, 92–95, 97, 108, 110 and 130.
- [Bundled survey](https://github.com/AgenticGraphics/Awesome-Agentic-Graphics/tree/8420af7eb21afdd7aafde31a84efd7e8f26f2ad6/agentic-literature-system/skill/references) (9 additional) — rows 59, 71, 72, 75, 76, 88, 89, 127 and 131.
- [Daily reports](https://github.com/AgenticGraphics/Awesome-Agentic-Graphics/tree/8420af7eb21afdd7aafde31a84efd7e8f26f2ad6/daily) (15 additional) — rows 60–63, 82, 96, 98–101, 106, 109, 111, 113 and 118. The 23 available reports run from November 16 through December 12, 2026.

The survey already contains LL3M, ViSculpt and 3AGameFactory-Motion. Two other leads remain outside the table.

- [GenRA](https://research.macpaw.com/publications/genra) uses text, views of a rigged asset and optional examples to generate or edit joint keyframes. The authors list an ECCV 2026 workshop paper. No arXiv ID, DOI or Semantic Scholar paper ID was verified.
- [OpenTopos](https://github.com/gaoypeng/opentopos) is a research preview for building procedural and articulated objects in Blender. A corresponding publication could not be verified.

</details>

<details>
<summary>Searches, date rules and coverage limits</summary>

The scan screened titles and abstracts. A paper qualified by public posting or publication within the window. For example, OmniMotionGPT, Ponymation and 3D-GPT first appeared on arXiv in 2023 and have qualifying conference publications. Rows labeled arXiv use the original posting year. Other rows use the listed venue’s publication year.

- **arXiv and Semantic Scholar** returned up to six recent hits per phrase per service. The phrases were `3D animal reconstruction`, `animal motion generation`, `quadruped pose estimation`, `automatic mesh rigging`, `skinning weight prediction`, `Blender 3D modeling agent`, `3D mesh editing`, `animatable 3D assets`, `animal motion capture`, `text to 3D animation`, `articulated 3D object generation`, `animal skeleton estimation`.
- **Semantic Scholar recommendations** used all six survey seeds, up to six hits each. The seeds were `3agamefactory-motion`, `animo`, `kirin`, `ll3m`, `oska` and `visculpt`.
- **Earlier work** received separate arXiv computer vision searches for 2024 and 2025. The queries were `3D animal pose`, `quadruped motion`, `animatable animals`, `animal reconstruction`, `mesh rigging`, with up to three results per year and phrase ranked by relevance.
- **Follow-up searches** covered animatable animals, text-driven quadruped motion, cross-species pose and motion transfer, automatic skeleton and skinning prediction, mesh generation and text-guided deformation. Individual paper pages, publisher records and Crossref helped resolve identities and dates. Semantic Scholar searches for `GenRA LLM Driven Animation` and `OpenTopos 3D procedural generation` returned no matches.

Both rate-limited Semantic Scholar searches succeeded on retry. Direct arXiv pages supplied the abstracts missed by two rate-limited batch requests. This is a sample of the literature, weighted toward recent work. Papers with a verified preprint may have a later publication that is absent from this report.

</details>

## Review table

Edit only the **Decision** column. See the [review instructions](../README.md) for the available decisions.

| # | Paper | Venue | Year | Keywords | Relevance | Decision |
|---|---|---|---|---|---|---|
| 1 | [AnimalLift: Reconstructing Animatable 3D Animals from a Single Image by Learning Canonical Shape, Texture, and Fur Maps](https://arxiv.org/abs/2609.09513) | arXiv | 2026 | 3D Reconstruction | Relevant | Pending |
| 2 | [Learning the 3D Fauna of the Web](https://arxiv.org/abs/2401.02400) | arXiv | 2024 | 3D Reconstruction, Rigging | Relevant | Pending |
| 3 | [AniMer: Animal Pose and Shape Estimation Using Family Aware Transformer](https://arxiv.org/abs/2412.00837) | arXiv | 2024 | 3D Reconstruction, Pose Estimation, Diffusion | Relevant | Pending |
| 4 | [PRIMA: Boosting Animal Mesh Recovery with Taxonomic Priors and Adaptation-Driven Data Bootstrapping](https://arxiv.org/abs/2606.02366) | arXiv | 2026 | 3D Reconstruction, Pose Estimation | Relevant | Pending |
| 5 | [CORGI: Consistency-Aware 3D Dog Reconstruction from a Single Image in the Wild](https://arxiv.org/abs/2607.00321) | arXiv | 2026 | 3D Reconstruction | Relevant | Pending |
| 6 | [C3DAG: Controlled 3D Animal Generation using 3D pose guidance](https://arxiv.org/abs/2406.07742) | arXiv | 2024 | 3D Modeling, Diffusion | Relevant | Pending |
| 7 | [AWOL: Analysis WithOut synthesis using Language](https://arxiv.org/abs/2404.03042) | arXiv | 2024 | 3D Modeling, VLM | Relevant | Pending |
| 8 | [Reconstructing Animals and the Wild](https://arxiv.org/abs/2411.18807) | arXiv | 2024 | 3D Reconstruction | Relevant | Pending |
| 9 | [MoReMouse: Monocular Reconstruction of Laboratory Mouse](https://arxiv.org/abs/2507.04258) | arXiv | 2025 | 3D Reconstruction | Relevant | Pending |
| 10 | [Vision-language models as zero-shot annotators for animal pose estimation](https://arxiv.org/abs/2612.13460) · [S2](https://www.semanticscholar.org/paper/5818ad0989b443446c8abdb0c0c6eaba17c24871) | arXiv | 2026 | Pose Estimation, VLM | Relevant | Pending |
| 11 | [SuperAnimal pretrained pose estimation models for behavioral analysis](https://doi.org/10.1038/s41467-024-48792-2) | Nature Communications | 2024 | Pose Estimation | Relevant | Pending |
| 12 | [Development of an anatomical body coding scheme toward automated full-body pose estimation of domestic cats](https://doi.org/10.3389/fvets.2026.2008594) · [S2](https://www.semanticscholar.org/paper/ebd0d1d2632a90c70777d21caad4c4d64b7620f7) | Frontiers in Veterinary Science | 2026 | Pose Estimation | Relevant | Pending |
| 13 | [Towards Texture- And Shape-Independent 3D Keypoint Estimation in Birds](https://arxiv.org/abs/2505.16633) | arXiv | 2025 | Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 14 | [Pose Splatter: A 3D Gaussian Splatting Model for Quantifying Animal Pose and Appearance](https://arxiv.org/abs/2505.18342) | arXiv | 2025 | 3D Reconstruction, Pose Estimation | Relevant | Pending |
| 15 | [BigMaQ: A Big Macaque Motion and Animation Dataset Bridging Image and 3D Pose Representations](https://arxiv.org/abs/2602.19874) | arXiv | 2026 | 3D Reconstruction, Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 16 | [Ponymation: Learning Articulated 3D Animal Motions from Unlabeled Online Videos](https://arxiv.org/abs/2312.13604) · [DOI](https://doi.org/10.1007/978-3-031-73232-4_6) | ECCV | 2024 | 3D Reconstruction, Motion Reconstruction, Motion Generation | Relevant | Pending |
| 17 | [Animal Avatars: Reconstructing Animatable 3D Animals from Casual Videos](https://arxiv.org/abs/2403.17103) | arXiv | 2024 | 3D Reconstruction, Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 18 | [4D-Animal: Freely Reconstructing Animatable 3D Animals from Videos](https://arxiv.org/abs/2507.10437) | arXiv | 2025 | 3D Reconstruction, Motion Reconstruction | Relevant | Pending |
| 19 | [Web-Scale Collection of Video Data for 4D Animal Reconstruction](https://arxiv.org/abs/2511.01169) | arXiv | 2025 | 3D Reconstruction, Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 20 | [ORMA: Optimization-based Monocular 4D Reconstruction of Articulated Animals](https://arxiv.org/abs/2609.37986) | arXiv | 2026 | 3D Reconstruction, Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 21 | [Progressive Pose-Guided 4D Animal Reconstruction from Monocular Video](https://arxiv.org/abs/2607.00157) | arXiv | 2026 | 3D Reconstruction, Motion Reconstruction, Rigging | Relevant | Pending |
| 22 | [PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos](https://doi.org/10.1145/3829340.3842279) · [S2](https://www.semanticscholar.org/paper/469d030134445e38b8c8e8da4526a10c1aa8eb1a) | SIGGRAPH Asia | 2026 | Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 23 | [FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery](https://arxiv.org/abs/2612.11369) | arXiv | 2026 | Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 24 | [TrackCast: Forecasting Object Motion as Full-Surface 3D Point Tracks](https://arxiv.org/abs/2611.37954) · [S2](https://www.semanticscholar.org/paper/f3c8bd3be5a29a1bee8f2a392205c4f8a7dde258) | arXiv | 2026 | Motion Reconstruction, Motion Generation | Relevant | Pending |
| 25 | [Cepheid: Decoupling Scale from Structure for Cross-Family Motion Completion](https://arxiv.org/abs/2610.18871) | arXiv | 2026 | Motion Reconstruction | Relevant | Pending |
| 26 | [OmniMotionGPT: Animal Motion Generation with Limited Data](https://arxiv.org/abs/2311.18303) | CVPR | 2024 | Motion Generation | Relevant | Pending |
| 27 | [Motion Avatar: Generate Human and Animal Avatars with Arbitrary Motion](https://arxiv.org/abs/2405.11286) | arXiv | 2024 | 3D Modeling, Motion Generation, AI Agents | Relevant | Pending |
| 28 | [X-MoGen: Unified Motion Generation across Humans and Animals](https://arxiv.org/abs/2508.05162) | arXiv | 2025 | Motion Generation | Relevant | Pending |
| 29 | [Behave Your Motion: Habit-preserved Cross-category Animal Motion Transfer](https://arxiv.org/abs/2507.07394) | arXiv | 2025 | Motion Generation | Relevant | Pending |
| 30 | [Two2Four: Generative Quadruped Puppeteering from Human Motion](https://arxiv.org/abs/2607.26108) · [DOI](https://doi.org/10.1111/cgf.70565) | Computer Graphics Forum | 2026 | Motion Generation, Diffusion | Relevant | Pending |
| 31 | [Learning to Generate Text-guided 3D Canine-Object Interactions via Video Diffusion Priors](https://doi.org/10.1145/3829340.3842360) · [S2](https://www.semanticscholar.org/paper/dab8284075cb1eb8c803e315149cadbda9460e5e) | SIGGRAPH Asia | 2026 | Motion Generation, Diffusion | Relevant | Pending |
| 32 | [RigAnything: Template-Free Autoregressive Rigging for Diverse 3D Assets](https://arxiv.org/abs/2502.09615) | ACM TOG | 2025 | Rigging, Diffusion | Relevant | Pending |
| 33 | [One Model to Rig Them All: Diverse Skeleton Rigging with UniRig](https://arxiv.org/abs/2504.12451) | arXiv | 2025 | Rigging | Relevant | Pending |
| 34 | [Anymate: A Dataset and Baselines for Learning 3D Object Rigging](https://arxiv.org/abs/2505.06227) | SIGGRAPH | 2025 | Rigging | Relevant | Pending |
| 35 | [ARMO: Autoregressive Rigging for Multi-Category Objects](https://arxiv.org/abs/2503.20663) | arXiv | 2025 | Rigging, Diffusion | Relevant | Pending |
| 36 | [Auto-Connect: Connectivity-Preserving RigFormer with Direct Preference Optimization](https://arxiv.org/abs/2506.11430) | arXiv | 2025 | Rigging | Relevant | Pending |
| 37 | [Puppeteer: Rig and Animate Your 3D Models](https://arxiv.org/abs/2508.10898) | arXiv | 2025 | Rigging, Motion Generation | Relevant | Pending |
| 38 | [AniGen: Unified $S^3$ Fields for Animatable 3D Asset Generation](https://arxiv.org/abs/2604.08746) | arXiv | 2026 | 3D Modeling, Rigging | Relevant | Pending |
| 39 | [Rigel3D: Rig-aware Latents for Animation-Ready 3D Asset Generation](https://arxiv.org/abs/2605.13129) | arXiv | 2026 | 3D Modeling, Rigging, VLM | Relevant | Pending |
| 40 | [ViP-Rig: Visual-Prompted Controllable Rigging](https://arxiv.org/abs/2607.27982) · [S2](https://www.semanticscholar.org/paper/155fc9ec30a5b7730ffa8b7bdc7521ee57ab07cf) | arXiv | 2026 | Rigging | Relevant | Pending |
| 41 | [RfM: Zero-Shot Rigging from Video Diffusion Models](https://arxiv.org/abs/2612.12264) · [S2](https://www.semanticscholar.org/paper/29a7b8a98cc3292732cd6214f7d0078284850950) | arXiv | 2026 | Rigging, Motion Generation, VLM, Diffusion | Relevant | Pending |
| 42 | [FlowRig: Unified Skeleton Generation for 3D and 4D Meshes via Flow Matching](https://arxiv.org/abs/2611.03775) · [S2](https://www.semanticscholar.org/paper/26a9a62063f7d541f3dc0c0540d33786e30f5eab) | arXiv | 2026 | Rigging, Motion Reconstruction | Relevant | Pending |
| 43 | [RigMo: Unifying Rig and Motion Learning for Generative Animation](https://arxiv.org/abs/2601.06378) | CVPR | 2026 | Rigging, Motion Reconstruction, Motion Generation | Relevant | Pending |
| 44 | [GaussiAnimate: Rig Animatable Categories with Level of Dynamics](https://arxiv.org/abs/2604.08547) | SIGGRAPH Asia | 2026 | Rigging, Motion Reconstruction, Motion Generation | Relevant | Pending |
| 45 | [G-Skin: Learning to Bind 3D Gaussians with Generative Visual Priors](https://arxiv.org/abs/2608.01726) · [S2](https://www.semanticscholar.org/paper/f258fe082f7df9ec84a1da27665641d4b514ef84) | arXiv | 2026 | Rigging | Relevant | Pending |
| 46 | [PhysRig: Differentiable Physics-Based Skinning and Rigging Framework for Realistic Articulated Object Modeling](https://arxiv.org/abs/2506.20936) | arXiv | 2025 | Rigging | Relevant | Pending |
| 47 | [PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement](https://arxiv.org/abs/2612.10443) · [S2](https://www.semanticscholar.org/paper/9581b91ead13f56fc92509b5b727a60ed0d9b296) | arXiv | 2026 | Rigging | Relevant | Pending |
| 48 | [TopoRig: Topology-Agnostic Facial Rigging via Multi-Source Supervision](https://arxiv.org/abs/2609.15746) · [S2](https://www.semanticscholar.org/paper/4af55a1c736b5d0b79f51a660075f3a7adac056b) | arXiv | 2026 | Rigging, Geometry Editing | Relevant | Pending |
| 49 | [Designing Animatable Stylized Characters with Multi-Layer 3D Gaussians](https://doi.org/10.1145/3829340.3842267) · [S2](https://www.semanticscholar.org/paper/4fc770601e67c96c5669b6635581696aad5b5f84) | SIGGRAPH Asia | 2026 | 3D Reconstruction, Rigging | Relevant | Pending |
| 50 | [Ani4D: Animatable 4D Mesh Reconstruction from Monocular Video](https://arxiv.org/abs/2612.06393) · [S2](https://www.semanticscholar.org/paper/92806260e5f556ff2d07bba9bc239072730e9f40) | arXiv | 2026 | 3D Reconstruction, Rigging, Motion Reconstruction | Relevant | Pending |
| 51 | [AnimaX: Animating the Inanimate in 3D with Joint Video-Pose Diffusion Models](https://arxiv.org/abs/2506.19851) | arXiv | 2025 | Motion Generation, Diffusion | Relevant | Pending |
| 52 | [SkelGen4D: Weakly-Supervised Skeleton-Based 4D Generation for Text-Driven Mesh Animation](https://arxiv.org/abs/2607.08246) | arXiv | 2026 | Motion Generation, Motion Reconstruction | Relevant | Pending |
| 53 | [Anchor4D: Geodesic-Aware Attention for Video-Driven Mesh Animation](https://arxiv.org/abs/2612.01125) · [S2](https://www.semanticscholar.org/paper/01737c4a9ad1cf85751b00b06dfcff74b08dd6fd) | arXiv | 2026 | Motion Reconstruction, Motion Generation | Relevant | Pending |
| 54 | [Skinned Motion Retargeting via Artifact-driven Kinematic Prior Refinement](https://arxiv.org/abs/2609.06517) | arXiv | 2026 | Motion Generation | Relevant | Pending |
| 55 | [Temporal Residual Jacobians For Rig-free Motion Transfer](https://arxiv.org/abs/2407.14958) | arXiv | 2024 | Motion Generation | Relevant | Pending |
| 56 | [Sync4D: Video Guided Controllable Dynamics for Physics-Based 4D Generation](https://arxiv.org/abs/2405.16849) | arXiv | 2024 | Motion Reconstruction, Motion Generation | Relevant | Pending |
| 57 | [AgentDreamer: Agentic 3D Motion Reasoning for Text-Controllable Physics Simulation](https://arxiv.org/abs/2610.30679) · [S2](https://www.semanticscholar.org/paper/6699e2b00b3ba948cb5173aa2059d0e87b5fbb62) | arXiv | 2026 | Motion Generation, AI Agents | Relevant | Pending |
| 58 | [Harness4D: Closed-Loop 4D Perception, Physical Verification, and Interaction-Specific Refinement for Agentic Monocular Real2Sim](https://arxiv.org/abs/2612.08678) · [S2](https://www.semanticscholar.org/paper/9156c36fbcec7bc11bbb245320eaeb7e71356a5d) | arXiv | 2026 | Motion Reconstruction, AI Agents | Relevant | Pending |
| 59 | [AgentSTAR: Agentic Shape Tracking and Reconstruction from Monocular Videos](https://arxiv.org/abs/2609.24487) | arXiv | 2026 | 3D Reconstruction, Pose Estimation, Motion Reconstruction, AI Agents, VLM | Relevant | Pending |
| 60 | [WorldSmith: Unified Agentic 3D and 4D Content Creation](https://arxiv.org/abs/2611.38609) · [S2](https://www.semanticscholar.org/paper/e2315b0a87f4c38479ed49a485910d1d6197f1e3) | arXiv | 2026 | 3D Modeling, Geometry Editing, Motion Generation, AI Agents, VLM | Relevant | Pending |
| 61 | [DuetCrafter: Agentic Hybrid 3D Modeling with Geometric Tools for High-Fidelity Mesh Generation](https://arxiv.org/abs/2612.06105) · [S2](https://www.semanticscholar.org/paper/fa96256be57027aedaf374d3f48e05798b6fbe7f) | arXiv | 2026 | 3D Modeling, Geometry Editing, AI Agents | Relevant | Pending |
| 62 | [SemProxy: Semantic 3D Proxies for Controllable Agentic 3D Modeling](https://arxiv.org/abs/2611.34414) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 63 | [MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds](https://arxiv.org/abs/2611.36484) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 64 | [Procedura: Agentic 3D Modeling with Procedural Control](https://arxiv.org/abs/2608.26238) | arXiv | 2026 | 3D Modeling, Geometry Editing, AI Agents | Relevant | Pending |
| 65 | [aDSL: Agentic 3D Creation via Joint Agent-Program Design](https://arxiv.org/abs/2608.17975) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 66 | [Nova3D: Code-Native Generation of Programmable 3D Assets](https://arxiv.org/abs/2607.22738) | arXiv | 2026 | 3D Modeling, Geometry Editing, Rigging, AI Agents | Relevant | Pending |
| 67 | [ShapeCraft: LLM Agents for Structured, Textured and Interactive 3D Modeling](https://arxiv.org/abs/2510.17603) | NeurIPS | 2025 | 3D Modeling, AI Agents | Relevant | Pending |
| 68 | [3D-GPT: Procedural 3D Modeling with Large Language Models](https://arxiv.org/abs/2310.12945) · [DOI](https://doi.org/10.1109/3DV66043.2025.00119) | 3DV | 2025 | 3D Modeling, AI Agents | Relevant | Pending |
| 69 | [L3GO: Language Agents with Chain-of-3D-Thoughts for Generating Unconventional Objects](https://arxiv.org/abs/2402.09052) · [DOI](https://doi.org/10.18653/v1/2025.naacl-demo.37) | NAACL Demo | 2025 | 3D Modeling, AI Agents | Relevant | Pending |
| 70 | [Idea23D: Collaborative LMM Agents Enable 3D Model Generation from Interleaved Multimodal Inputs](https://arxiv.org/abs/2404.04363) | COLING | 2025 | 3D Modeling, AI Agents, VLM | Relevant | Pending |
| 71 | [3DFroMLLM: 3D Prototype Generation only from Pretrained Multimodal LLMs](https://arxiv.org/abs/2508.08821) | arXiv | 2025 | 3D Modeling, AI Agents, VLM | Relevant | Pending |
| 72 | [From Idea to Co-Creation: A Planner-Actor-Critic Framework for Agent Augmented 3D Modeling](https://arxiv.org/abs/2601.05016) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 73 | [Hunyuan3D Studio: End-to-End AI Pipeline for Game-Ready 3D Asset Generation](https://arxiv.org/abs/2509.12815) | arXiv | 2025 | 3D Modeling | Relevant | Pending |
| 74 | [Code Any Shape: Feedforward 3D Program Generation from a Single Image](https://arxiv.org/abs/2612.11712) · [S2](https://www.semanticscholar.org/paper/dc00b34e36941ef329496b7d0e9e5b5e314e87a4) | arXiv | 2026 | 3D Modeling, 3D Reconstruction, VLM | Relevant | Pending |
| 75 | [MeshCoder: LLM-Powered Structured Mesh Code Generation from Point Clouds](https://arxiv.org/abs/2508.14879) | arXiv | 2025 | 3D Reconstruction, Geometry Editing | Relevant | Pending |
| 76 | [3D-CoS: A New 3D Reconstruction Paradigm Based on VLM Code Synthesis](https://arxiv.org/abs/2606.10478) | arXiv | 2026 | 3D Reconstruction, Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 77 | [Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning](https://arxiv.org/abs/2601.11109) | arXiv | 2026 | 3D Reconstruction, Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 78 | [MeshAnything: Artist-Created Mesh Generation with Autoregressive Transformers](https://arxiv.org/abs/2406.10163) | arXiv | 2024 | 3D Modeling | Relevant | Pending |
| 79 | [SubDGuide: A Modeler-Inspired Agentic Workflow for Mesh-to-SubD Reconstruction](https://arxiv.org/abs/2610.11721) | arXiv | 2026 | 3D Reconstruction, Geometry Editing, AI Agents | Relevant | Pending |
| 80 | [LCQRemesh: Loop-Constrained Quad Remeshing for Animation](https://arxiv.org/abs/2612.14255) | arXiv | 2026 | 3D Modeling, Geometry Editing, VLM | Relevant | Pending |
| 81 | [TaskPart: Downstream-Oriented Part Decomposition of 3D Assets](https://arxiv.org/abs/2612.11164) · [S2](https://www.semanticscholar.org/paper/87d5a398d293c405f12bd226f7c72850500332d9) | arXiv | 2026 | 3D Modeling, Rigging | Relevant | Pending |
| 82 | [PartAgent: Agentic 3D Part Segmentation via Expert Integration and Closed-Loop Refinement](https://arxiv.org/abs/2611.32554) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 83 | [BlenderAlchemy: Editing 3D Graphics with Vision-Language Models](https://arxiv.org/abs/2404.17672) · [DOI](https://doi.org/10.1007/978-3-031-73024-5_18) | ECCV | 2024 | Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 84 | [MagicClay: Sculpting Meshes With Generative Neural Fields](https://arxiv.org/abs/2403.02460) | arXiv | 2024 | Geometry Editing | Relevant | Pending |
| 85 | [ParSEL: Parameterized Shape Editing with Language](https://arxiv.org/abs/2405.20319) | arXiv | 2024 | Geometry Editing | Relevant | Pending |
| 86 | [Handle-based Mesh Deformation Guided By Vision Language Model](https://arxiv.org/abs/2506.04562) | arXiv | 2025 | Geometry Editing, VLM | Relevant | Pending |
| 87 | [PoseAlign: Sculpting Pose-Consistent Meshes via Text-Guided Deformation](https://arxiv.org/abs/2607.10560) | CGI | 2026 | Geometry Editing | Relevant | Pending |
| 88 | [EZBlender: Efficient 3D Editing with Plan-and-ReAct Agent](https://arxiv.org/abs/2601.07143) | arXiv | 2026 | Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 89 | [Vinedresser3D: Agentic Text-guided 3D Editing](https://arxiv.org/abs/2602.19542) | arXiv | 2026 | Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 90 | [SculptGS: Sculpting Gaussian Scene Edits into Refined Meshes](https://arxiv.org/abs/2612.16913) · [S2](https://www.semanticscholar.org/paper/fd27850a31b7fdfc4b8b3db9e5692ed93b95f5e3) | arXiv | 2026 | Geometry Editing, 3D Reconstruction | Relevant | Pending |
| 91 | [BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs](https://arxiv.org/abs/2611.10768) · [S2](https://www.semanticscholar.org/paper/2e3ee86fd2511e690ad45d72b03d3bd97f991d8f) | arXiv | 2026 | Geometry Editing, AI Agents, VLM | Relevant | Pending |
| 92 | [ArtiMo: Agent-Driven Articulated Mesh Animation](https://arxiv.org/abs/2608.20699) | arXiv | 2026 | Motion Generation, AI Agents, VLM | Relevant | Pending |
| 93 | [Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model](https://arxiv.org/abs/2410.13882) | ICLR | 2025 | 3D Modeling, Rigging, AI Agents, VLM | Relevant | Pending |
| 94 | [Articraft: An Agentic System for Scalable Articulated 3D Asset Generation](https://arxiv.org/abs/2605.15187) | arXiv | 2026 | 3D Modeling, Rigging, AI Agents | Relevant | Pending |
| 95 | [Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark](https://arxiv.org/abs/2610.13947) | arXiv | 2026 | 3D Modeling, Rigging, AI Agents | Relevant | Pending |
| 96 | [PhysAg3D: Bridging 3D Generative and Agentic Models for High-Fidelity and Physically-Interactive Assets](https://arxiv.org/abs/2610.39924) | arXiv | 2026 | 3D Reconstruction, Rigging, AI Agents, VLM | Relevant | Pending |
| 97 | [DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation](https://arxiv.org/abs/2609.23103) | arXiv | 2026 | 3D Modeling, 3D Reconstruction, AI Agents, VLM | Relevant | Pending |
| 98 | [AgentAssemble: Self-Improving Agents for Articulated 3D Asset Assembly](https://arxiv.org/abs/2611.40798) | arXiv | 2026 | 3D Modeling, Rigging, AI Agents | Relevant | Pending |
| 99 | [RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation](https://arxiv.org/abs/2612.10470) · [S2](https://www.semanticscholar.org/paper/8b9a29e3c4f693d0f504b855fb1a20d956646271) | arXiv | 2026 | 3D Modeling, Rigging, AI Agents | Relevant | Pending |
| 100 | [ArticuLatent: Grounding Articulation in Generative Latent Space](https://arxiv.org/abs/2612.04937) · [S2](https://www.semanticscholar.org/paper/9fb4c1d9430c387c4b72deeac1ce32013e0629f2) | arXiv | 2026 | 3D Modeling, Rigging, AI Agents, VLM | Relevant | Pending |
| 101 | [PlanSimArt: Image-Grounded Structural Planning with a Multimodal Large Language Model for Simulation-Ready Articulated Asset Generation](https://arxiv.org/abs/2612.06124) | arXiv | 2026 | 3D Reconstruction, Rigging, VLM | Relevant | Pending |
| 102 | [AffordArt: Generating Interaction-Ready Articulated 3D Assets for Robotic Manipulation](https://arxiv.org/abs/2612.10836) · [S2](https://www.semanticscholar.org/paper/92c5f32b61d01b4cf6b8193b091f4544643964be) | arXiv | 2026 | 3D Reconstruction, Rigging | Relevant | Pending |
| 103 | [SuperArt: Articulated Object Decomposition with Consistent Superquadrics](https://arxiv.org/abs/2612.10413) · [S2](https://www.semanticscholar.org/paper/65f52adca207b1d32bfae8575f6960af65b188dc) | arXiv | 2026 | 3D Reconstruction, Motion Reconstruction | Relevant | Pending |
| 104 | [Rigging Verified Rigid Units via Latent Motion-Grounded Kinematics for Single-Image Articulated Object Generation](https://arxiv.org/abs/2612.08693) · [S2](https://www.semanticscholar.org/paper/29a6f988dae7865eb11abac7dc73d0a855bb3ec2) | arXiv | 2026 | 3D Reconstruction, Rigging | Relevant | Pending |
| 105 | [ArtiWorld: LLM-Driven Articulation of 3D Objects in Scenes](https://arxiv.org/abs/2511.12977) · [DOI](https://doi.org/10.1145/3767308.3836286) · [S2](https://www.semanticscholar.org/paper/54f57c47b0dd07fa868e925128edc552f3d596f6) | ACM Multimedia | 2026 | 3D Reconstruction, Rigging | Relevant | Pending |
| 106 | [USDCraft v2: Self-Improving Physics-Typed Programmatic Modeling of Everyday Objects for Simulation](https://arxiv.org/abs/2612.03411) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 107 | [BlenderArena: A Professional-Pipeline Benchmark for 3D Agents](https://arxiv.org/abs/2612.19785) · [S2](https://www.semanticscholar.org/paper/e1d36cc38f4d31df887fc804146568a925b03bdd) | arXiv | 2026 | 3D Modeling, Geometry Editing, Rigging, AI Agents | Relevant | Pending |
| 108 | [3DCodeBench: Benchmarking Agentic Procedural 3D Modeling Via Code](https://arxiv.org/abs/2606.01057) | arXiv | 2026 | 3D Modeling, AI Agents, VLM | Relevant | Pending |
| 109 | [3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing](https://arxiv.org/abs/2610.38231) · [S2](https://www.semanticscholar.org/paper/1e0eead3a14eb95742e90b2a0a5a4548dd6564fd) | arXiv | 2026 | Geometry Editing, AI Agents | Relevant | Pending |
| 110 | [BlenderGym: Benchmarking Foundational Model Systems for Graphics Editing](https://arxiv.org/abs/2504.01786) · [DOI](https://doi.org/10.1109/CVPR52734.2025.01731) | CVPR | 2025 | 3D Reconstruction, Geometry Editing, VLM | Relevant | Pending |
| 111 | [3DCodeFactory: Scaling Training Data for 3D Code Agents](https://arxiv.org/abs/2611.28783) · [S2](https://www.semanticscholar.org/paper/2b77b6fae6899e048015cced67513c4db7224d9a) | arXiv | 2026 | 3D Modeling, AI Agents | Relevant | Pending |
| 112 | [4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling](https://arxiv.org/abs/2612.22564) · [S2](https://www.semanticscholar.org/paper/953f4bdb2fc000b1c2b3b49375decb8a2835c5d5) | arXiv | 2026 | 3D Reconstruction, Motion Generation, Motion Reconstruction, AI Agents | Relevant | Pending |
| 113 | [AgentReconArena: Benchmarking VLM Agents on 3D Reconstruction](https://arxiv.org/abs/2612.15179) | arXiv | 2026 | 3D Reconstruction, AI Agents, VLM | Relevant | Pending |
| 114 | [Video Models are Excellent Motion Models](https://arxiv.org/abs/2611.32432) · [S2](https://www.semanticscholar.org/paper/987ade2dcfac963cfd32da15b1ed4902efa57aeb) | arXiv | 2026 | Motion Generation, Motion Reconstruction | Relevant | Pending |
| 115 | [Advances and Trends in the 3D Reconstruction of the Shape and Motion of Animals](https://arxiv.org/abs/2508.16062) | arXiv | 2025 | 3D Reconstruction, Pose Estimation, Motion Reconstruction | Relevant | Pending |
| 116 | [Towards Multi-Modal Animal Pose Estimation: A Survey and In-Depth Analysis](https://arxiv.org/abs/2410.09312) | arXiv | 2024 | Pose Estimation | Relevant | Pending |
| 117 | [Modeling Animal Motion From Observation to Synthesis: A Review](https://doi.org/10.1002/cav.70193) · [S2](https://www.semanticscholar.org/paper/bd83d9f72e8ee2286afe6df51f83c7065aed3115) | Computer Animation and Virtual Worlds | 2026 | Pose Estimation, Motion Generation, Motion Reconstruction | Relevant | Pending |
| 118 | [3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications](https://arxiv.org/abs/2612.17181) · [S2](https://www.semanticscholar.org/paper/90b92dbc20c6cb22a042c4d7dda3468532327577) | arXiv | 2026 | 3D Modeling, 3D Reconstruction, Geometry Editing, AI Agents | Relevant | Pending |
| 119 | [LLM-Enhanced 3D Generation: A Survey](https://doi.org/10.1007/s11263-026-03051-3) · [S2](https://www.semanticscholar.org/paper/84b11f0ea85ebb6d979d6ed57df4bc9facbf5606) | International Journal of Computer Vision | 2026 | 3D Modeling, Geometry Editing, Motion Generation | Relevant | Pending |
| 120 | [Generate, Track, Match (GTM): Zero-Shot 3D Shape Correspondence via Video Generation](https://arxiv.org/abs/2612.05610) · [S2](https://www.semanticscholar.org/paper/897f2657ca5b21b324dc42e4c057e7eaf52a18a8) | arXiv | 2026 | Rigging | Potentially relevant | Pending |
| 121 | [From general-purpose software to laboratory-specific methods: coding-agent-assisted animal tracking](https://arxiv.org/abs/2612.21387) | arXiv | 2026 | Motion Reconstruction, AI Agents | Potentially relevant | Pending |
| 122 | [Contactless lameness detection based on pose estimation in dairy cows using a lightweight 1D-CNN architecture](https://doi.org/10.1186/s12917-026-06102-6) · [S2](https://www.semanticscholar.org/paper/c9174d579f6016889ae5d03aa27d05dca27c13db) | BMC Veterinary Research | 2026 | Pose Estimation | Potentially relevant | Pending |
| 123 | [QuadFM: Foundational Text-Driven Quadruped Motion Dataset for Generation and Control](https://arxiv.org/abs/2603.24021) | arXiv | 2026 | Motion Generation | Potentially relevant | Pending |
| 124 | [Reinforcement Learning from Wild Animal Videos](https://arxiv.org/abs/2412.04273) | arXiv | 2024 | Motion Generation | Potentially relevant | Pending |
| 125 | [Make-It-Animatable: An Efficient Framework for Authoring Animation-Ready 3D Characters](https://arxiv.org/abs/2411.18197) | arXiv | 2024 | Rigging | Potentially relevant | Pending |
| 126 | [RigAnyFace: Scaling Neural Facial Mesh Auto-Rigging with Unlabeled Data](https://arxiv.org/abs/2511.18601) | arXiv | 2025 | Rigging | Potentially relevant | Pending |
| 127 | [In-Context Model Predictive Generation: Open-Vocabulary Motion Synthesis from Language Models to Physics](https://arxiv.org/abs/2606.26981) | arXiv | 2026 | Motion Generation, AI Agents | Potentially relevant | Pending |
| 128 | [Frequency-Aware Text-to-Motion Generation](https://arxiv.org/abs/2611.35805) · [S2](https://www.semanticscholar.org/paper/c286f17f495672fcd83fc0e9ae37b9e77a6c4955) | arXiv | 2026 | Motion Generation, Diffusion | Potentially relevant | Pending |
| 129 | [Cartoon Motion Model](https://doi.org/10.1145/3829340.3842315) · [S2](https://www.semanticscholar.org/paper/9dbfe7ef2f56c158e60e10b9497cf4c8dbfd8b57) | SIGGRAPH Asia | 2026 | Motion Generation | Potentially relevant | Pending |
| 130 | [BlenderLLM: Training Large Language Models for Computer-Aided Design with Self-improvement](https://arxiv.org/abs/2412.14203) | arXiv | 2024 | 3D Modeling | Potentially relevant | Pending |
| 131 | [3D-PreMise: Can Large Language Models Generate 3D Shapes with Sharp Features and Parametric Control?](https://arxiv.org/abs/2401.06437) | arXiv | 2024 | 3D Modeling, AI Agents | Potentially relevant | Pending |

## Animal shape and pose

### 1. AnimalLift: Reconstructing Animatable 3D Animals from a Single Image by Learning Canonical Shape, Texture, and Fur Maps

**Summary** AnimalLift estimates a neutral mesh, surface texture and individual fur strands from one animal photograph.

**Why relevant** Shared mesh connectivity and fur coordinates let an animator change the pose while keeping the coat attached.

### 2. Learning the 3D Fauna of the Web

**Summary** 3D-Fauna learns a bank of skinned body shapes from web images and reconstructs a jointed quadruped mesh from a single photo.

**Why relevant** Its shared shape bank offers a way to cover over 100 species without building a template for each.

### 3. AniMer: Animal Pose and Shape Estimation Using Family Aware Transformer

**Summary** AniMer predicts a quadruped’s shape and pose from a photograph. Its training data include synthetic images paired with 3D body parameters.

**Why relevant** Family labels help distinguish animals with similar poses and different body proportions.

### 4. PRIMA: Boosting Animal Mesh Recovery with Taxonomic Priors and Adaptation-Driven Data Bootstrapping

**Summary** PRIMA uses features trained on biological taxonomy to recover an articulated animal mesh from an image. It refines and filters estimates to generate 3D training labels.

**Why relevant** The approach targets species with few examples and provides a way to reuse existing 2D annotations.

### 5. CORGI: Consistency-Aware 3D Dog Reconstruction from a Single Image in the Wild

**Summary** CORGI converts one dog photo into a standard pose, generates views around the animal and fits an animatable 3D dog while accounting for disagreements between views.

**Why relevant** It addresses the risk that invented views distort the proportions of an individual dog.

### 6. C3DAG: Controlled 3D Animal Generation using 3D pose guidance

**Summary** C3DAG takes a description and a 3D pose, builds a rough animal from simple shapes and uses the pose to guide generation of a detailed 3D model.

**Why relevant** An artist can set limb positions before generating surface detail, reducing ambiguity in a text prompt.

### 7. AWOL: Analysis WithOut synthesis using Language

**Summary** AWOL maps a description or image to parameters of an existing shape model and uses them to generate a quadruped or tree.

**Why relevant** Its animal examples show how language can control body shape while retaining editable model parameters.

### 8. Reconstructing Animals and the Wild

**Summary** RAW infers a structured 3D scene containing an animal and surrounding natural features from a single photograph.

**Why relevant** The reconstructed terrain gives context for checking the animal’s placement and scale.

### 9. MoReMouse: Monocular Reconstruction of Laboratory Mouse

**Summary** MoReMouse reconstructs a laboratory mouse’s 3D surface from a single image using a network specialized for small animals.

**Why relevant** It gives a species-specific comparison for methods that assume larger quadruped proportions.

### 10. Vision-language models as zero-shot annotators for animal pose estimation

**Summary** This study asks vision-language models to mark named anatomical points in animal images and tests the resulting labels by training pose estimators.

**Why relevant** It measures when uncertainty can guide human review of occluded or loosely defined joints, a useful check for OSKA.

### 11. SuperAnimal pretrained pose estimation models for behavioral analysis

**Summary** SuperAnimal predicts body landmarks across species from images and adapts to unlabeled videos to stabilize keypoint tracks.

**Why relevant** It supplies pretrained quadruped and mouse baselines for estimating pose with little new annotation.

### 12. Development of an anatomical body coding scheme toward automated full-body pose estimation of domestic cats

**Summary** The authors turn feline anatomy and visibility judgments into a 35-point body map, annotate shelter photos and train models to locate those points.

**Why relevant** The documented choices about spine, limb and tail landmarks give a concrete reference for evaluating automatically proposed cat skeletons.

### 13. Towards Texture- And Shape-Independent 3D Keypoint Estimation in Birds

**Summary** The method extracts silhouettes of individual pigeons in multiple camera views, predicts landmarks and triangulates them into tracked 3D poses.

**Why relevant** The setup tests how well bird keypoints transfer when plumage and species change.

### 14. Pose Splatter: A 3D Gaussian Splatting Model for Quantifying Animal Pose and Appearance

**Summary** Pose Splatter uses animal silhouettes and images to recover 3D shape, appearance and compact pose descriptors for rodents and zebra finches.

**Why relevant** It captures subtle body changes that a sparse joint list can miss.

### 15. BigMaQ: A Big Macaque Motion and Animation Dataset Bridging Image and 3D Pose Representations

**Summary** BigMaQ fits individual textured macaque meshes to recordings of interacting monkeys and pairs images with 3D pose and shape estimates.

**Why relevant** The dataset extends surface tracking to primates and provides examples where two animals occlude each other.

## Animal motion and animation

### 16. Ponymation: Learning Articulated 3D Animal Motions from Unlabeled Online Videos

**Summary** Ponymation learns body shape, texture and articulated motion from unlabeled animal videos. At inference it can animate an animal from a single image.

**Why relevant** It provides an early comparison for learning motion from web video without labeled poses.

### 17. Animal Avatars: Reconstructing Animatable 3D Animals from Casual Videos

**Summary** Animal Avatars fits a deformable dog model to a single-camera video, recovering changing poses and a textured body that can be posed again.

**Why relevant** Dense correspondences help keep details such as spots aligned as the animal moves.

### 18. 4D-Animal: Freely Reconstructing Animatable 3D Animals from Videos

**Summary** 4D-Animal fits a parametric animal across video frames using dense image features, silhouettes and part alignment to reconstruct an animatable sequence.

**Why relevant** The method offers an alternative when sparse joint detectors fail on unfamiliar species.

### 19. Web-Scale Collection of Video Data for 4D Animal Reconstruction

**Summary** The authors turn web videos into annotated animal clips, build the Animal-in-Motion benchmark and fit a 3D model over each sequence.

**Why relevant** This is a source for evaluating video reconstruction and checking when 2D scores conceal errors in 3D body shape.

### 20. ORMA: Optimization-based Monocular 4D Reconstruction of Articulated Animals

**Summary** ORMA fits individualized animal geometry to an articulated template and combines per-frame pose with camera estimates to recover motion in world coordinates.

**Why relevant** Separating body shape from articulation can preserve an unusual animal’s proportions even when the pose estimator uses a generic body.

### 21. Progressive Pose-Guided 4D Animal Reconstruction from Monocular Video

**Summary** This method reconstructs a moving animal from one video using Gaussian splats, bilateral symmetry, part anchors and learned skinning weights.

**Why relevant** It shows how to refine a poor starting pose or template while keeping the two sides of the body consistent.

### 22. PhysPony: Physics-Aware Global Horse Motion Reconstruction from In-the-Wild Videos

**Summary** PhysPony estimates a horse’s path and joint motion from a single video, then refines the sequence in a physics simulation.

**Why relevant** Its contact checks address sliding hooves and inconsistent gaits that local joint predictions can miss.

### 23. FootAnchor: Gait-Grounded Metric Scale Refinement for Online 3D Mesh Recovery

**Summary** FootAnchor estimates camera scale from intervals when a planted foot should stay still, refining world-space body motion from monocular video.

**Why relevant** Its quadruped tests make it a candidate for separating camera movement from an animal’s stride.

### 24. TrackCast: Forecasting Object Motion as Full-Surface 3D Point Tracks

**Summary** TrackCast uses a short video history to forecast 3D trajectories for visible and hidden surface points. It also provides the AiM-Track animal dataset.

**Why relevant** Separate estimates of travel and body deformation support comparison with joint-based motion prediction.

### 25. Cepheid: Decoupling Scale from Structure for Cross-Family Motion Completion

**Summary** Cepheid infers dense surface motion from sparse vertex tracks using a learned deformation pattern and a separately estimated motion scale.

**Why relevant** It applies directly to tracked animal footage when only a few surface points are reliable.

### 26. OmniMotionGPT: Animal Motion Generation with Limited Data

**Summary** OmniMotionGPT uses paired human and animal motion encoders to turn text into animal movements with limited labeled data. It also introduces AnimalML3D.

**Why relevant** It supplies a baseline for testing how much human motion data can help a text-driven animal generator.

### 27. Motion Avatar: Generate Human and Animal Avatars with Arbitrary Motion

**Summary** Motion Avatar uses a language model to plan the creation of a character and its movements from a text request, supported by the Zoo-300K animal motion dataset.

**Why relevant** It connects species selection, body creation and action generation in one workflow.

### 28. X-MoGen: Unified Motion Generation across Humans and Animals

**Summary** X-MoGen learns a shared skeleton representation for humans and animals, then predicts movements from a text description and body information.

**Why relevant** Its UniMo4D dataset and unseen-species tests help evaluate whether a shared skeleton preserves differences in body proportions.

### 29. Behave Your Motion: Habit-preserved Cross-category Animal Motion Transfer

**Summary** Behave Your Motion transfers an action between animal categories using a separate model of each category’s characteristic movements.

**Why relevant** It distinguishes copying a trajectory from reproducing an action in the target animal’s usual gait.

### 30. Two2Four: Generative Quadruped Puppeteering from Human Motion

**Summary** Two2Four maps ordinary human movement to quadruped animation with a two-stage diffusion model and optional head or limb controls.

**Why relevant** It lets a performer direct an animal character even when corresponding limbs serve different functions.

### 31. Learning to Generate Text-guided 3D Canine-Object Interactions via Video Diffusion Priors

**Summary** ZeroCOI uses a text prompt, object geometry and a video diffusion model to generate a dog’s movement and position it around an object.

**Why relevant** It extends animal text-to-motion evaluation to contact, placement and interaction with unfamiliar shapes.

## Rigging and skinning

### 32. RigAnything: Template-Free Autoregressive Rigging for Diverse 3D Assets

**Summary** RigAnything predicts a tree of joints and skinning weights from a 3D shape, using diffusion to refine joint positions.

**Why relevant** Its tests on insects, marine creatures and quadrupeds make it particularly useful for evaluating rigs beyond a fixed mammal skeleton.

### 33. One Model to Rig Them All: Diverse Skeleton Rigging with UniRig

**Summary** UniRig encodes a skeleton as a sequence and learns how each bone influences points on an input model. It produces a joint hierarchy and skinning weights.

**Why relevant** The accompanying Rig-XL collection supports comparisons on irregular skeletons across many asset types.

### 34. Anymate: A Dataset and Baselines for Learning 3D Object Rigging

**Summary** Anymate pairs 230,000 models with artist-created rigs and evaluates separate predictors for joint locations, connectivity and skinning weights.

**Why relevant** The separate tests help diagnose which stage caused a bad deformation.

### 35. ARMO: Autoregressive Rigging for Multi-Category Objects

**Summary** ARMO predicts joint positions and connections together from a mesh, using a learned sequence representation and a diffusion model. Its OmniRig dataset includes varied starting poses.

**Why relevant** The range of body plans and poses makes it useful for testing assets that arrive outside a standard rest pose.

### 36. Auto-Connect: Connectivity-Preserving RigFormer with Direct Preference Optimization

**Summary** Auto-Connect generates an explicit branching skeleton for a shape and selects influential bones for each vertex using distance along the surface.

**Why relevant** Its connectivity checks address broken branches, while surface distance can help distinguish limbs that lie close together.

### 37. Puppeteer: Rig and Animate Your 3D Models

**Summary** Puppeteer predicts the skeleton and vertex weights of a static 3D model and optimizes motion to animate the resulting rig.

**Why relevant** It provides a complete baseline for comparing the movement of generated and artist-made assets after automatic rigging.

### 38. AniGen: Unified $S^3$ Fields for Animatable 3D Asset Generation

**Summary** AniGen creates a surface, a skeleton and skinning weights together from a single image using three aligned spatial fields.

**Why relevant** The representation supports variable joint counts and lets the survey compare joint generation with fitting a rig after mesh creation.

### 39. Rigel3D: Rig-aware Latents for Animation-Ready 3D Asset Generation

**Summary** Rigel3D generates a mesh, joint hierarchy and skinning weights from an image. It can label the joints using visual and language features.

**Why relevant** Semantic joint labels could connect unfamiliar skeletons to an existing motion library.

### 40. ViP-Rig: Visual-Prompted Controllable Rigging

**Summary** ViP-Rig accepts a mesh, a drawn skeleton and a map of desired rigidity to generate or edit the joint tree and vertex weights.

**Why relevant** It gives an artist a way to correct a missing branch or a stiff tail without rebuilding the entire rig.

### 41. RfM: Zero-Shot Rigging from Video Diffusion Models

**Summary** Rig-from-Motion tests possible actions on a static mesh with a video diffusion model and optimizes a compact skeleton, common skinning weights and one motion per action.

**Why relevant** It can infer which parts should bend even when no hand-rigged training examples are available.

### 42. FlowRig: Unified Skeleton Generation for 3D and 4D Meshes via Flow Matching

**Summary** FlowRig predicts a skeleton for one mesh or a sequence of consistently aligned skeletons for moving meshes. Users can specify the number of bones.

**Why relevant** It allows direct tests of the trade-off between rig complexity and temporal stability.

### 43. RigMo: Unifying Rig and Motion Learning for Generative Animation

**Summary** RigMo learns bones, skinning weights and time-varying transformations from moving meshes without manual rig labels. Its motion representation also supports synthesis.

**Why relevant** It gives a route from existing surface animations to reusable controls and new movements.

### 44. GaussiAnimate: Rig Animatable Categories with Level of Dynamics

**Summary** GaussiAnimate converts moving meshes or Gaussian splats into a skeleton, bones and skinning weights, then blends observed part motions into new poses.

**Why relevant** It lets animators reuse captured deformations even when a simple joint rotation misses local motion.

### 45. G-Skin: Learning to Bind 3D Gaussians with Generative Visual Priors

**Summary** G-Skin takes a 3D Gaussian asset and a skeleton, then uses pose-controlled synthetic images to optimize how the bones influence each Gaussian.

**Why relevant** It addresses skinning for assets that have no explicit mesh edges or surface connectivity.

### 46. PhysRig: Differentiable Physics-Based Skinning and Rigging Framework for Realistic Articulated Object Modeling

**Summary** PhysRig embeds a skeleton inside a deformable volume and simulates how the surrounding material responds to bone motion.

**Why relevant** Flexible ears, trunks and soft tissue give concrete tests for deformation beyond standard weighted bone transforms.

### 47. PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement

**Summary** Pose-Interpolation Smoothness adjusts skinning weights by comparing a mesh deformed halfway between two poses with the average of the two posed surfaces.

**Why relevant** It offers a postprocessing step for reducing twisting and volume loss while preserving the skeleton and animation software.

### 48. TopoRig: Topology-Agnostic Facial Rigging via Multi-Source Supervision

**Summary** TopoRig maps facial action controls and mesh landmarks to vertex offsets while preserving the input face topology.

**Why relevant** It addresses expression control for characters whose face meshes have different vertex layouts.

### 49. Designing Animatable Stylized Characters with Multi-Layer 3D Gaussians

**Summary** This system fits a rigged mesh and several layers of Gaussian appearance to one or more character drawings, producing an editable animated character.

**Why relevant** Keeping the drawing style separate from skeletal deformation is useful for stylized animal assets.

## Animation and motion transfer

### 50. Ani4D: Animatable 4D Mesh Reconstruction from Monocular Video

**Summary** Ani4D takes a monocular video and optionally a rigged model. It estimates poses across frames and converts them into joint transforms and a skinned mesh sequence.

**Why relevant** It tests whether reconstruction can preserve rigid parts and produce an animation on a supplied skeleton.

### 51. AnimaX: Animating the Inanimate in 3D with Joint Video-Pose Diffusion Models

**Summary** AnimaX conditions joint video and pose diffusion on a rendered model and action prompt. It triangulates joint predictions and uses inverse kinematics to animate the mesh.

**Why relevant** Its support for arbitrary skeletons makes it a close comparison for text-driven character animation.

### 52. SkelGen4D: Weakly-Supervised Skeleton-Based 4D Generation for Text-Driven Mesh Animation

**Summary** SkelGen4D fits skeletons to animated meshes for training and generates editable joint motion from a text description.

**Why relevant** The Truebones Zoo evaluation connects weakly supervised motion generation to animal animation.

### 53. Anchor4D: Geodesic-Aware Attention for Video-Driven Mesh Animation

**Summary** Anchor4D turns a static mesh and a single-view video into a moving mesh with consistent vertex identities, using distances along the surface to guide motion.

**Why relevant** It helps keep parts that touch briefly, such as a tail and flank, from moving as one.

### 54. Skinned Motion Retargeting via Artifact-driven Kinematic Prior Refinement

**Summary** This retargeting method transfers a motion between skeletons and uses intersections in the posed target mesh to correct joint movement.

**Why relevant** It addresses collisions when a motion is applied to a character with different proportions.

### 55. Temporal Residual Jacobians For Rig-free Motion Transfer

**Summary** The method predicts local changes in shape over time and combines them to transfer a motion to a new mesh without a rig.

**Why relevant** It supplies a comparison for scanned characters that lack a skeleton or intermediate keyframes.

### 56. Sync4D: Video Guided Controllable Dynamics for Physics-Based 4D Generation

**Summary** Sync4D extracts groups of points that move together in a reference video and transfers their motion to a 3D Gaussian asset using physical simulation.

**Why relevant** It separates the motion source from the target geometry, enabling transfer across object categories.

### 57. AgentDreamer: Agentic 3D Motion Reasoning for Text-Controllable Physics Simulation

**Summary** AgentDreamer translates text and scene geometry into timed 3D paths, then fits a physical simulator to produce the requested movement.

**Why relevant** Its explicit action order and trajectory constraints provide a way to check multi-step motion prompts.

### 58. Harness4D: Closed-Loop 4D Perception, Physical Verification, and Interaction-Specific Refinement for Agentic Monocular Real2Sim

**Summary** Harness4D turns object tracks and depth from one video into a Blender animation. An agent revises frames where contact, occlusion or silhouettes disagree with the observations.

**Why relevant** Its checks for mesh intersections can catch motion errors that a single camera view conceals.

### 59. AgentSTAR: Agentic Shape Tracking and Reconstruction from Monocular Videos

**Summary** AgentSTAR infers a shape and joint structure from video, then alternates visual comparisons and pose optimization to recover object tracks.

**Why relevant** It tests how much a structured articulated model helps when parts are occluded or move rapidly.

## 3D modeling and reconstruction

### 60. WorldSmith: Unified Agentic 3D and 4D Content Creation

**Summary** WorldSmith uses a vision-language agent to write and revise Blender programs that edit existing meshes, animate native rigs and assemble scenes.

**Why relevant** It connects the survey’s separate editing and motion tasks and checks whether edits preserve the original asset.

### 61. DuetCrafter: Agentic Hybrid 3D Modeling with Geometric Tools for High-Fidelity Mesh Generation

**Summary** DuetCrafter combines procedural parts with generated free-form meshes based on views of an object. It aligns contact regions and deforms parts to improve the fit.

**Why relevant** Combining generated and procedural parts can help with curved organic surfaces that are difficult to describe entirely in code.

### 62. SemProxy: Semantic 3D Proxies for Controllable Agentic 3D Modeling

**Summary** SemProxy lets users name, place and resize 3D boxes representing parts. An agent turns this layout and optional references into a detailed model.

**Why relevant** An artist can specify proportions and relative positions before the agent fills in the shape.

### 63. MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds

**Summary** MeshAxiom produces a triangle mesh from one image and a requested face count. An agent checks and repairs the result for export and assembly.

**Why relevant** It makes polygon count an explicit input and measures its effect on later rigging and editing.

### 64. Procedura: Agentic 3D Modeling with Procedural Control

**Summary** Procedura turns a description into a program of named parts with explicit attachment constraints. It tests each connection and uses visual feedback to refine the assembly.

**Why relevant** Part attachments can be checked again after changing dimensions or adding a moving component.

### 65. aDSL: Agentic 3D Creation via Joint Agent-Program Design

**Summary** The aDSL agents convert text or an image into a shape program expressed through spatial relationships, then execute the program and repair constraint violations.

**Why relevant** Relative placement rules can keep paired or repeated parts attached as the shape changes.

### 66. Nova3D: Code-Native Generation of Programmable 3D Assets

**Summary** Nova3D converts text or image specifications into Blender code with named components, parent relationships, local controls and optional joints.

**Why relevant** Its evaluation asks whether a model stays editable and whether its generated joints work.

### 67. ShapeCraft: LLM Agents for Structured, Textured and Interactive 3D Modeling

**Summary** ShapeCraft breaks a description into a graph of modeling tasks and uses agents to iteratively build and paint a procedural 3D object.

**Why relevant** It keeps the construction steps available for customization and animation after generation.

### 68. 3D-GPT: Procedural 3D Modeling with Large Language Models

**Summary** 3D-GPT uses separate agents to expand a brief, assign modeling tasks and set procedural parameters in Blender.

**Why relevant** It provides an early baseline for turning language into editable procedural controls.

### 69. L3GO: Language Agents with Chain-of-3D-Thoughts for Generating Unconventional Objects

**Summary** L3GO converts unusual object descriptions into meshes by assembling simple components and testing their placement in Blender.

**Why relevant** Its benchmark probes part counts and layouts that depart from familiar shapes, useful for evaluating unusual body plans.

### 70. Idea23D: Collaborative LMM Agents Enable 3D Model Generation from Interleaved Multimodal Inputs

**Summary** Idea23D combines text, example images and existing 3D models. Agents generate prompts, choose generation tools and critique candidate models.

**Why relevant** It allows a design brief to reuse both a reference animal and an existing mesh.

### 71. 3DFroMLLM: 3D Prototype Generation only from Pretrained Multimodal LLMs

**Summary** 3DFroMLLM uses a designer, a programmer and a visual reviewer to build 3D prototypes with labeled parts from object requests.

**Why relevant** The resulting labels make it possible to render synthetic part annotations for training or testing.

### 72. From Idea to Co-Creation: A Planner-Actor-Critic Framework for Agent Augmented 3D Modeling

**Summary** A planner assigns modeling steps to an execution agent while a critic and a human supervisor review the evolving Blender object.

**Why relevant** It provides a comparison for separating the effects of automated feedback and artist intervention.

### 73. Hunyuan3D Studio: End-to-End AI Pipeline for Game-Ready 3D Asset Generation

**Summary** Hunyuan3D Studio converts a description or concept image into a polygonal model with surface coordinates and physically based textures.

**Why relevant** The pipeline covers part generation, mesh construction and texture preparation needed before an asset enters a game engine.

### 74. Code Any Shape: Feedforward 3D Program Generation from a Single Image

**Summary** Code Any Shape translates one image into an editable geometry program in a single prediction, using paired images, shapes and code for training.

**Why relevant** It offers a comparison for agents that need repeated renders and revisions to reconstruct an object.

### 75. MeshCoder: LLM-Powered Structured Mesh Code Generation from Point Clouds

**Summary** MeshCoder converts a point cloud into a Blender Python script organized by semantic part.

**Why relevant** It makes scanned geometry editable by changing the code for an individual component.

### 76. 3D-CoS: A New 3D Reconstruction Paradigm Based on VLM Code Synthesis

**Summary** 3D-CoS evaluates vision-language models that reconstruct objects as Blender scripts, then tests localized edits requested in text.

**Why relevant** Its comparison with point-cloud editing measures how well each representation preserves unaffected regions.

### 77. Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning

**Summary** VIGA reconstructs an image as a program, renders it and uses visual discrepancies to guide further code changes.

**Why relevant** Its BlenderBench tasks test how inspection across multiple steps improves spatial alignment.

### 78. MeshAnything: Artist-Created Mesh Generation with Autoregressive Transformers

**Summary** MeshAnything learns from meshes made by artists to generate compact polygon meshes that match a supplied 3D shape.

**Why relevant** It addresses the excessive face counts that make many reconstruction outputs difficult to edit.

### 79. SubDGuide: A Modeler-Inspired Agentic Workflow for Mesh-to-SubD Reconstruction

**Summary** SubDGuide converts a dense mesh into a sparse control cage for a smooth subdivision surface. An agent inspects the fit and chooses local repairs or rolls them back.

**Why relevant** The result gives artists a manageable set of controls for editing curved surfaces.

### 80. LCQRemesh: Loop-Constrained Quad Remeshing for Animation

**Summary** LCQRemesh uses a vision-language model to suggest edge directions and a geometric solver to form closed loops in a quadrilateral mesh.

**Why relevant** Edge loops around eyes and joints help a mesh hold its shape during animation.

### 81. TaskPart: Downstream-Oriented Part Decomposition of 3D Assets

**Summary** TaskPart uses rules for a chosen task to split a fused 3D surface into labeled parts and complete their missing geometry.

**Why relevant** It can separate a character from its accessories or identify moving components before rigging.

### 82. PartAgent: Agentic 3D Part Segmentation via Expert Integration and Closed-Loop Refinement

**Summary** PartAgent combines 3D region proposals with labels from rendered views, then inspects and corrects the proposed part boundaries.

**Why relevant** Its verified partitions can supply masks for localized geometry edits and later rig construction.

## Geometry editing

### 83. BlenderAlchemy: Editing 3D Graphics with Vision-Language Models

**Summary** BlenderAlchemy starts with text or a reference image and searches for Blender operations that change procedural geometry, materials or lighting. A visual evaluator checks each result.

**Why relevant** It provides a baseline for judging how well an editing agent can choose and sequence software operations.

### 84. MagicClay: Sculpting Meshes With Generative Neural Fields

**Summary** MagicClay uses a prompt and a selected region of a mesh to sculpt new detail, keeping a continuous distance field aligned with the mesh.

**Why relevant** It supports repeated changes to one feature while protecting previously edited areas.

### 85. ParSEL: Parameterized Shape Editing with Language

**Summary** ParSEL turns an instruction and a segmented mesh into an editing program. Adjustable parameters control the magnitude of each change.

**Why relevant** The editable parameters let users try several body proportions from one instruction.

### 86. Handle-based Mesh Deformation Guided By Vision Language Model

**Summary** A vision-language model selects handles on a mesh and predicts where to move them from several viewpoints. The method combines these predictions into a 3D deformation.

**Why relevant** The handle locations give an explicit way to inspect how a language instruction moves the surface.

### 87. PoseAlign: Sculpting Pose-Consistent Meshes via Text-Guided Deformation

**Summary** PoseAlign edits the proportions and local surface details of a mesh from text while constraining the original pose.

**Why relevant** It separates shape changes from pose changes when creating variants of a posed character.

### 88. EZBlender: Efficient 3D Editing with Plan-and-ReAct Agent

**Summary** EZBlender plans a requested scene edit, then lets an agent make local decisions while applying it in Blender.

**Why relevant** It examines how to reduce delay during interactive editing without losing track of the overall request.

### 89. Vinedresser3D: Agentic Text-guided 3D Editing

**Summary** Vinedresser3D identifies the requested region and edit type from a model and text, chooses a useful camera view and fills in the edited 3D region.

**Why relevant** It tests whether a localized change can preserve surrounding geometry without requiring the user to draw a mask.

### 90. SculptGS: Sculpting Gaussian Scene Edits into Refined Meshes

**Summary** SculptGS reconstructs a mesh from an edited Gaussian scene and moves individual vertices to capture local details visible across views.

**Why relevant** It converts edits that appear in rendered images into actual surface relief.

### 91. BlenderFORGE: Framework for Optimizing Reactive 3D-Graphics Editing Ability of MLLMs

**Summary** BlenderFORGE trains vision-language agents to modify Blender scenes through Python and scores the resulting scene state on tasks including shape-key editing.

**Why relevant** It offers a way to evaluate numerical deformation controls independently of how a render looks.

## Articulated and deformable assets

### 92. ArtiMo: Agent-Driven Articulated Mesh Animation

**Summary** ArtiMo converts a text instruction and an articulated mesh with specified joint limits into coordinated part motion. An agent reviews rendered keyframes and corrects errors.

**Why relevant** It provides a direct comparison for multi-step motion planning when one movement must precede another.

### 93. Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model

**Summary** Articulate-Anything uses text, images or video to retrieve meshes and write code for an interactive 3D object. A second agent evaluates and corrects the proposed joints.

**Why relevant** It links visual evidence of movement to an explicit articulation that a simulator can execute.

### 94. Articraft: An Agentic System for Scalable Articulated 3D Asset Generation

**Summary** Articraft agents write programs defining parts, geometry, joints and tests, then use validation feedback to produce articulated models.

**Why relevant** Its collection of verified assets supports comparisons of automatic joint design across object categories.

### 95. Towards Physically Grounded Articulated 3D Assets: A Multi-Agent Pipeline and Benchmark

**Summary** Artisan takes object specifications and uses multiple agents and simulation feedback to build articulated assets with mass and material properties.

**Why relevant** Its benchmark checks collisions, gravity stability and usability alongside visual similarity.

### 96. PhysAg3D: Bridging 3D Generative and Agentic Models for High-Fidelity and Physically-Interactive Assets

**Summary** PhysAg3D turns a photograph into a textured mesh, infers joints and deformable regions, and binds the surface to those controls. An agent revises the model after testing interactions.

**Why relevant** It covers assets that combine rigid parts with regions that bend or compress.

### 97. DiagGen: Agentic Generation of Deformable Assets with Sim-based Diagnostics for Robotic Simulation

**Summary** DiagGen predicts parts and materials from a photo. A vision-language agent probes the model in a simulator and revises the geometry or material settings based on its response.

**Why relevant** The diagnostic tests help distinguish a bad shape from a bad stiffness estimate.

### 98. AgentAssemble: Self-Improving Agents for Articulated 3D Asset Assembly

**Summary** AgentAssemble takes separate meshes, a reference image and a joint template and outputs an articulated assembly. It revises its assembly procedure using errors from earlier models.

**Why relevant** It tests whether recurring pivot and alignment errors can be corrected across a collection.

### 99. RoboCodeVerse: Scaling Sim-Verified Articulated Assets as Code for Robot Manipulation

**Summary** RoboCodeVerse writes programs for jointed objects and revises them using measurements from a physics simulator.

**Why relevant** Each program records moving parts and joints, supplying explicit labels for evaluating generated articulation.

### 100. ArticuLatent: Grounding Articulation in Generative Latent Space

**Summary** ArticuLatent uses geometric features from a 3D generator, a click on each moving part and a proposed joint graph to predict part boundaries and joint parameters.

**Why relevant** It tests how far sparse user guidance can go when fully annotated rigs are scarce.

### 101. PlanSimArt: Image-Grounded Structural Planning with a Multimodal Large Language Model for Simulation-Ready Articulated Asset Generation

**Summary** PlanSimArt infers part locations, joints and physical attributes from one image before generating geometry that follows the plan.

**Why relevant** Its intermediate plan exposes hidden components and their intended connections before assembly.

### 102. AffordArt: Generating Interaction-Ready Articulated 3D Assets for Robotic Manipulation

**Summary** AffordArt uses a photo, part masks and a part count to predict object geometry, part boundaries, joints and regions suitable for contact.

**Why relevant** It connects articulation to specific places where a character or other object can interact with a prop.

### 103. SuperArt: Articulated Object Decomposition with Consistent Superquadrics

**Summary** SuperArt compares point clouds of the same object in different states to recover shared geometric primitives and the motions of articulated parts.

**Why relevant** It provides a compact representation for inferring which components move together from repeated observations.

### 104. Rigging Verified Rigid Units via Latent Motion-Grounded Kinematics for Single-Image Articulated Object Generation

**Summary** This method selects complete rigid parts from candidate reconstructions of one image and estimates joints by reasoning about the motion they allow.

**Why relevant** It tests joint quality by moving the reconstructed parts and checking the consequences of errors.

### 105. ArtiWorld: LLM-Driven Articulation of 3D Objects in Scenes

**Summary** ArtiWorld identifies objects in 3D scenes and uses point clouds and language-based reasoning to turn them into articulated simulator models.

**Why relevant** It adds joints to assets that are already in a scene while retaining their original shape.

### 106. USDCraft v2: Self-Improving Physics-Typed Programmatic Modeling of Everyday Objects for Simulation

**Summary** USDCraft v2 builds everyday objects as connected rigid bodies, rods, shells and volumes. A coding agent reuses simulation failures to improve later models.

**Why relevant** Its mixed physical representations can support objects with flexible appendages attached to rigid parts.

## Evaluation, datasets and surveys

### 107. BlenderArena: A Professional-Pipeline Benchmark for 3D Agents

**Summary** BlenderArena gives agents production tasks in Blender and checks delivered files for properties such as topology, rigging, deformation and exportability.

**Why relevant** Its tests can reveal a broken rig or unusable mesh even when the rendered result looks correct.

### 108. 3DCodeBench: Benchmarking Agentic Procedural 3D Modeling Via Code

**Summary** 3DCodeBench asks agents to turn text and image references into modeling code and evaluates both execution and perceived shape quality.

**Why relevant** Its evaluation identifies disconnected parts and failed software calls, two problems that can also arise in LL3M.

### 109. 3DCodeEdit: Benchmarking Instruction-Guided 3D Program Editing

**Summary** 3DCodeEdit asks models to change existing Blender programs in response to instructions. Reviewers score the rendered edits against task-specific checklists.

**Why relevant** It separates simple parameter changes from structural modifications and tests whether feedback repairs the wrong geometry.

### 110. BlenderGym: Benchmarking Foundational Model Systems for Graphics Editing

**Summary** BlenderGym evaluates vision-language systems on code-based graphics editing and reconstruction tasks in Blender.

**Why relevant** It helps compare the value of generating more candidate edits with spending more effort checking them.

### 111. 3DCodeFactory: Scaling Training Data for 3D Code Agents

**Summary** 3DCodeFactory converts raw text into reference images, modeling tasks and scored examples of agents writing and revising 3D code.

**Why relevant** The released interaction histories can train a modeling agent to use feedback across several attempts.

### 112. 4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling

**Summary** 4DCodeArena gives agents an image or the beginning of a video plus a goal, then scores the Blender scene and its animated continuation separately.

**Why relevant** It can distinguish a failure to reconstruct an initial pose from a failure to continue the motion.

### 113. AgentReconArena: Benchmarking VLM Agents on 3D Reconstruction

**Summary** AgentReconArena compares agents that reconstruct editable objects and layouts from real indoor scans. It scores geometry, identity, placement, appearance and stability.

**Why relevant** The separate measures help isolate the effects of visual reasoning and the tools available to the agent.

### 114. Video Models are Excellent Motion Models

**Summary** This evaluation converts outputs from video generators and specialized motion models into a common 3D skeleton representation, then compares motion quality and instruction following.

**Why relevant** It offers a shared evaluation for methods that use video to generate motion and those that predict joints directly.

### 115. Advances and Trends in the 3D Reconstruction of the Shape and Motion of Animals

**Summary** This survey groups animal shape and motion recovery methods by observation type, 3D representation, reconstruction strategy and training data.

**Why relevant** It provides a map of which methods require a species template, a particular camera setup or labeled motion.

### 116. Towards Multi-Modal Animal Pose Estimation: A Survey and In-Depth Analysis

**Summary** This review organizes animal pose methods by sensor, learning setup and output, and catalogs 2D and 3D datasets and metrics.

**Why relevant** It helps identify which pose estimates can be compared across camera, depth and other sensing setups.

### 117. Modeling Animal Motion From Observation to Synthesis: A Review

**Summary** This review follows animal motion from observation and pose estimation through representation, generation and evaluation across published benchmarks.

**Why relevant** It connects capture and synthesis studies that use different datasets and measures of motion quality.

### 118. 3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications

**Summary** This survey organizes methods that express geometry, motion and interaction as executable programs. It catalogs training data and benchmarks and proposes tests based on subsequent edits.

**Why relevant** It identifies evaluation choices that can distort comparisons between code-based asset generators.

### 119. LLM-Enhanced 3D Generation: A Survey

**Summary** This survey groups ways language models translate natural-language requests into static 3D content, interactive edits and dynamic sequences.

**Why relevant** It places object editing and motion generation in a shared taxonomy of language-driven tools.

## Methods with potential for transfer

### 120. Generate, Track, Match (GTM): Zero-Shot 3D Shape Correspondence via Video Generation

**Summary** Generate, Track, Match synthesizes transitions between views of two shapes, tracks points through the video and projects them back onto the target surface.

**Why relevant** Correspondences tested on SMAL animals could carry landmarks or skinning weights to a new mesh. The method itself predicts matches.

### 121. From general-purpose software to laboratory-specific methods: coding-agent-assisted animal tracking

**Summary** The authors use a coding agent to adapt SwisTrack for animal videos. The updated tracker returns individual trajectories and maintains identities across frames.

**Why relevant** Selecting tracks that stay with one animal could prevent identity switches before fitting a moving mesh.

### 122. Contactless lameness detection based on pose estimation in dairy cows using a lightweight 1D-CNN architecture

**Summary** The authors extract cow skeletons from walking videos and study how pose quality and the way clips are grouped affect gait classification.

**Why relevant** Holding out entire videos helps prevent examples from the same sequence appearing in both training and evaluation.

### 123. QuadFM: Foundational Text-Driven Quadruped Motion Dataset for Generation and Control

**Summary** QuadFM pairs quadruped robot motions with action labels, scenarios and commands, then trains a text-conditioned generator and controller.

**Why relevant** Its command categories could help structure an animal motion dataset. Robot joint limits would need adaptation.

### 124. Reinforcement Learning from Wild Animal Videos

**Summary** This study learns a robot locomotion controller by scoring simulated movements with an action recognizer trained on wildlife footage.

**Why relevant** The visual scoring approach could supervise an animated quadruped when no 3D reference trajectory exists.

### 125. Make-It-Animatable: An Efficient Framework for Authoring Animation-Ready 3D Characters

**Summary** Make-It-Animatable predicts bones, skinning weights and pose transforms for humanoids represented by meshes or Gaussian splats.

**Why relevant** Its shared treatment of both representations could guide an animal rigger, although the training focus is humanoid.

### 126. RigAnyFace: Scaling Neural Facial Mesh Auto-Rigging with Unlabeled Data

**Summary** RigAnyFace converts neutral face meshes, including disconnected components, into sets of expression shapes using rigged examples and image supervision.

**Why relevant** Its treatment of separate eyeballs could help with animal faces after adapting the human expression controls.

### 127. In-Context Model Predictive Generation: Open-Vocabulary Motion Synthesis from Language Models to Physics

**Summary** This method proposes sequences of human movement from text and uses simulation and language agreement to select each continuation.

**Why relevant** A quadruped simulator could play the same role when checking whether a sequence of requested actions remains physically feasible.

### 128. Frequency-Aware Text-to-Motion Generation

**Summary** A diffusion model uses separate frequency controls for body parts to turn written descriptions into human skeletal motion.

**Why relevant** Those controls could separate fast paw movements from slower torso motion in a gait model.

### 129. Cartoon Motion Model

**Summary** Cartoon Motion Model adapts captured human motion to hand-animated character sequences and lets users control the degree of exaggeration.

**Why relevant** The same distinction between source motion and style could guide retargeting to stylized animal characters.

### 130. BlenderLLM: Training Large Language Models for Computer-Aided Design with Self-improvement

**Summary** BlenderLLM learns to generate CAD scripts from instructions by iteratively improving its own training examples. BlendNet and CADBench support evaluation.

**Why relevant** Its script checks could help train procedural asset generators, though CAD tasks provide limited evidence about organic shapes.

### 131. 3D-PreMise: Can Large Language Models Generate 3D Shapes with Sharp Features and Parametric Control?

**Summary** 3D-PreMise evaluates language models that turn design requests into parameterized industrial shapes and revise the results with visual feedback.

**Why relevant** Its tests for reliable parameter control could be adapted to proportions and part counts in procedural character models.
