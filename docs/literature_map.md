# Literature Map

Generated: 2026-06-11T10:08:12Z

## Scope And Method

This landscape contains 1300 OpenAlex-derived entries ranked for deformable manipulation, with 300 serious-skim papers, 225 deep-read papers, and 100 hostile-prior papers. The row-level mechanism fields are heuristic extractions from title, abstract, venue, concepts, citations, and query provenance; low-abstract rows are marked with low annotation confidence.

Field box: robot manipulation and control of deformable, soft, cloth, rope, cable, tissue, and other history-dependent objects, including perception, planning, dynamics, simulation, tactile feedback, and sim-to-real methods when they bear directly on embodied physical interaction.

## Landscape Clusters

| Cluster | Count | What It Covers |
|---|---:|---|
| learning/latent dynamics | 320 | learned policies, graph models, latent states, imitation, and datasets |
| tactile/perception | 286 | tactile, force, haptic, and multimodal deformation estimation |
| rope/cable/DLO | 158 | deformable linear objects including rope, cable, thread, wires, and sutures |
| simulation/sim-to-real | 110 | FEM, differentiable simulation, digital twins, and sim-to-real transfer |
| general robotics/control | 98 | relevant robot control or manipulation work outside a tighter cluster |
| surgical/tissue | 84 | surgical and tissue manipulation under deformation and safety constraints |
| model-based/planning | 77 | MPC, trajectory optimization, dynamics models, and planners |
| visual/shape servoing | 66 | closed-loop visual shape tracking and shape servo controllers |
| cloth/garment | 59 | cloth, garments, laundry, textiles, folding, and fabric manipulation |
| soft solid/food | 30 | soft solids, food, gels, foams, and compliant object handling |
| memory/hysteresis/material | 12 | hysteresis, viscoelasticity, plasticity, creep, and material history |

## Hidden Assumptions That May Be False

1. instantaneous geometry is a Markov state.
2. rest shape and rest length are fixed.
3. stiffness is stationary over an episode.
4. damping and relaxation time constants are fixed.
5. material history can be absorbed into process noise.
6. wrinkles and folds are reversible geometric features.
7. quasi-static deformation dominates inertial effects.
8. contact friction is stable and spatially uniform.
9. grasp points do not induce local plastic strain.
10. calibrated simulation parameters remain valid after repeated loading.
11. a single observation view captures the relevant deformation state.
12. tactile readings are local enough to ignore global retained strain.
13. object identity is more important than object history.
14. goals are specified only by visible shape.
15. the controller never needs to spend actions resetting material state.
16. training trajectories cover the latent material memories seen at test time.
17. failure is visible before it becomes irreversible.
18. cloth, rope, and soft solids can share one memoryless dynamics prior.
19. action effects are path independent.
20. external humidity, temperature, fatigue, and wear are negligible.
21. operator demonstrations contain no hidden material conditioning.
22. benchmark resets restore the same initial physical state.
23. rolled, stretched, knotted, and compressed histories are equivalent after observation alignment.
24. plastic deformation is rare enough to exclude from the state.
25. delayed rebound can be ignored during closed-loop control.
26. state estimation errors are independent of material memory.
27. the energy stored in deformation is not a task-relevant resource.
28. history-dependent constraints can be represented by a fixed action bound.

## Serious Skim: Representative Top Papers By Cluster

### cloth/garment
- **Standardization of Cloth Objects and its Relevance in Robotic Manipulation** (2024, venue not recorded). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Functional Fibers and Fabrics for Soft Robotics, Wearables, and HumanRobot Interface** (2020, Advanced Materials). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **An EasytoImplement Toolkit to Create Versatile and HighPerformance HASEL Actuators for Untethered Soft Robots** (2019, Advanced Science). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A versatile end effector for grabbing and spreading of flaky deformable object manipulation** (2023, Mechanical sciences). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **3D Knitting for Pneumatic Soft Robotics** (2023, Advanced Functional Materials). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Goal-Conditioned Action Space Reduction for Deformable Object Manipulation** (2023, venue not recorded). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### general robotics/control
- **Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities** (2022, Advanced Materials). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Current Designs of Robotic Arm Grippers: A Comprehensive Systematic Review** (2023, Robotics). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Taxonomy of Deformable Object Shape Control** (2024, IEEE Robotics and Automation Letters). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Autonomous aerial robotics for package delivery: A technical review** (2023, Journal of Field Robotics). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Magnetic Continuum Robot for Intelligent Manipulation in Medical Applications** (2025, SmartBot). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Continuous Backbone Continuum Robot Manipulators** (2013, ISRN Robotics). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### learning/latent dynamics
- **Embedded real-time objects hardness classification for robotic grippers** (2023, Future Generation Computer Systems). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Offline-Online Learning of Deformation Model for Cable Manipulation With Graph Neural Networks** (2022, IEEE Robotics and Automation Letters). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Learning Neural Force Manifolds for Sim2Real Robotic Symmetrical Paper Folding** (2024, IEEE Transactions on Automation Science and Engineering). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Modeling of Deformable Objects for Robotic Manipulation: A Tutorial and Review** (2020, Frontiers in Robotics and AI). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Learning Latent Graph Dynamics for Visual Manipulation of Deformable Objects** (2022, 2022 International Conference on Robotics and Automation (ICRA)). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Data-Driven Robotic Manipulation of Cloth-like Deformable Objects: The Present, Challenges and Future Prospects** (2023, Sensors). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### memory/hysteresis/material
- **Modeling inelastic deformation** (1988, ACM SIGGRAPH Computer Graphics). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Learning Fingertip Force to Grasp Deformable Objects for Soft Wearable Robotic Glove With TSM** (2021, IEEE Robotics and Automation Letters). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Asymmetric elastoplasticity of stacked graphene assembly actualizes programmable untethered soft robotics** (2020, Nature Communications). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A review of 3D printing processes and materials for soft robotics** (2020, Rapid Prototyping Journal). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **SolidLiquid State Transformable Magnetorheological Millirobot** (2022, ACS Applied Materials & Interfaces). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A fluidic relaxation oscillator for reprogrammable sequential actuation in soft robots** (2022, Matter). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### model-based/planning
- **Learning where to trust unreliable models in an unstructured world for deformable object manipulation** (2021, Science Robotics). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Model Predictive Control for Dynamic Cloth Manipulation: Parameter Learning and Experimental Validation** (2024, IEEE Transactions on Control Systems Technology). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Dual-Arm Mobile Manipulation Planning of a Long Deformable Object in Industrial Installation** (2023, IEEE Robotics and Automation Letters). Mechanism: motion planning with a deformable object representation.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Self-Supervised Learning of State Estimation for Manipulating Deformable Linear Objects** (2020, IEEE Robotics and Automation Letters). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Deformable and Fragile Object Manipulation: A Review and Prospects** (2025, Sensors). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Robotic Manipulation of Deformable Cells for Orientation Control** (2019, IEEE Transactions on Robotics). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### rope/cable/DLO
- **Keypoint-Based Planar Bimanual Shaping of Deformable Linear Objects Under Environmental Constraints With Hierarchical Action Framework** (2022, IEEE Robotics and Automation Letters). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Robotic Manipulation of Sperm as a Deformable Linear Object** (2022, IEEE Transactions on Robotics). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Manipulating deformable objects by interleaving prediction, planning, and control** (2020, The International Journal of Robotics Research). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **TWISTER Hand: Underactuated Robotic Gripper Inspired by Origami Twisted Tower** (2020, IEEE Transactions on Robotics). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Path planning for deformable linear objects** (2006, IEEE Transactions on Robotics). Mechanism: motion planning with a deformable object representation.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Model-based Manipulation of Deformable Linear Objects by Multivariate Dynamic Splines** (2020, venue not recorded). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### simulation/sim-to-real
- **Inverse design of nonlinear mechanical metamaterials via video denoising diffusion models** (2023, Nature Machine Intelligence). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Magnetic Soft Materials and Robots** (2022, Chemical Reviews). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A Robot-Object Unified Modeling Method for Deformable Object Manipulation in Constrained Environments** (2024, IEEE/ASME Transactions on Mechatronics). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Sim-to-Real Surgical Robot Learning and Autonomous Planning for Internal Tissue Points Manipulation Using Reinforcement Learning** (2023, IEEE Robotics and Automation Letters). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Accounting for Directional Rigidity and Constraints in Control for Manipulation of Deformable Objects without Physical Simulation** (2018, venue not recorded). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **On deformable object handling: Model-based motion planning for human-robot co-manipulation** (2022, CIRP Annals). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### soft solid/food
- **Soft Robotic Grippers** (2018, Advanced Materials). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Optimal Cosserat-based deformation control for robotic manipulation of linear objects** (2023, venue not recorded). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Comparison of Different Technologies for Soft Robotics Grippers** (2021, Sensors). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Model-independent vision-based indirect manipulation of unknown deformable objects using the da Vinci surgical robotic system** (2021, venue not recorded). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Modeling, learning, perception, and control methods for deformable object manipulation** (2021, Science Robotics). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Stimuli-Responsive Polymers for Soft Robotics** (2021, Annual Review of Control Robotics and Autonomous Systems). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### surgical/tissue
- **Real-to-Sim Deformable Object Manipulation: Optimizing Physics Models with Residual Mappings for Robotic Surgery** (2024, venue not recorded). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Ferromagnetic soft catheter robots for minimally invasive bioprinting** (2021, Nature Communications). Mechanism: force/tactile perception and feedback.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Magnetically Actuated Continuum Medical Robots: A Review** (2023, Advanced Intelligent Systems). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Droplet Generation and Manipulation in Microfluidics: A Comprehensive Overview of Passive and Active Strategies** (2025, Biosensors). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Reconfigurable multifunctional ferrofluid droplet robots** (2020, Proceedings of the National Academy of Sciences). Mechanism: task-specific perception, modeling, or control pipeline.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Robotic Manipulation of Deformable Rope-Like Objects Using Differentiable Compliant Position-Based Dynamics** (2023, IEEE Robotics and Automation Letters). Mechanism: physics simulation or differentiable deformable model.
  - Less novel: using FEM/differentiable simulation for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### tactile/perception
- **Review of soft fluidic actuators: classification and materials modeling analysis** (2021, Smart Materials and Structures). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A Sensory Soft Robotic Gripper Capable of Learning-Based Object Recognition and Force-Controlled Grasping** (2022, IEEE Transactions on Automation Science and Engineering). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **ManiFoundation Model for General-Purpose Robotic Manipulation of Contact Synthesis with Arbitrary Objects and Robots** (2024, venue not recorded). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Hyperelastic modelling of arterial layers with distributed collagen fibre orientations** (2005, Journal of The Royal Society Interface). Mechanism: model-based planning or predictive control over deformation.
  - Less novel: planning with a deformable dynamics model and closed-loop replanning
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Simulation of object and human skin formations in a grasping task** (1989, venue not recorded). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **A Simple Electric Soft Robotic Gripper with High-Deformation Haptic Feedback** (2019, venue not recorded). Mechanism: force/tactile perception and feedback.
  - Less novel: building task-specific deformable-object manipulation pipelines
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

### visual/shape servoing
- **Visual Tracking of Deformation and Classification of Non-Rigid Objects with Robot Hand Probing** (2017, Robotics). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **DeformerNet based 3D Deformable Objects Shape Servo Control for Bimanual Robot Manipulation** (2024, venue not recorded). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Fourier-Based Shape Servoing: A New Feedback Method to Actively Deform Soft Objects into Desired 2-D Image Contours** (2017, IEEE Transactions on Robotics). Mechanism: closed-loop visual/shape servoing.
  - Less novel: using visual shape feedback as the central control signal
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Lattice-Based Shape Tracking and Servoing of Elastic Objects** (2023, IEEE Transactions on Robotics). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **Learning Robotic Manipulation through Visual Planning and Acting** (2019, venue not recorded). Mechanism: learned dynamics, policy, or latent representation.
  - Less novel: using learned latent dynamics or graph/vision policies for deformable manipulation
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
- **As-Rigid-as-Possible Shape Servoing** (2022, IEEE Robotics and Automation Letters). Mechanism: history-dependent material or hysteresis model.
  - Less novel: modeling hysteresis or viscoelasticity as a material/control phenomenon
  - Open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

## Direction Candidates After The Sweep

1. **Material-memory state control.** Treat retained strain/rest-shape bias as a state component that must be estimated, written, erased, and planned over. This attacks the Markov-geometry assumption directly.
2. **Memory-reset primitives for cloth/rope.** Learn or design actions whose only purpose is to drive latent memory into a certified basin before shape manipulation. Strong in practice, but narrower and closer to existing reset/conditioning protocols.
3. **Contact-history reachable sets.** Replace fixed action bounds with history-conditioned reachable sets for deformable object planning. Formal but less immediately demonstrable without hardware.
4. **Benchmark protocol for hidden material memory.** Exposes a flaw in current evaluation, but is forbidden as a benchmark-only move unless paired with a central mechanism.

## Strongest Hostile Papers

1. **Modeling inelastic deformation** (1988, ACM SIGGRAPH Computer Graphics). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
2. **Physical properties of the liver for needle insertion control** (2005, venue not recorded). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; plastic or damage accumulation is outside the task state; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
3. **Keypoint-Based Planar Bimanual Shaping of Deformable Linear Objects Under Environmental Constraints With Hierarchical Action Framework** (2022, IEEE Robotics and Automation Letters). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; bending/twist history can be ignored once centerline geometry is observed; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
4. **Review of soft fluidic actuators: classification and materials modeling analysis** (2021, Smart Materials and Structures). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; local contact readings identify global retained strain; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
5. **Embedded real-time objects hardness classification for robotic grippers** (2023, Future Generation Computer Systems). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
6. **Hyperelastic modelling of arterial layers with distributed collagen fibre orientations** (2005, Journal of The Royal Society Interface). Mechanism: model-based planning or predictive control over deformation.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; local contact readings identify global retained strain
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
7. **State of the Art and Future Opportunities in MRI-Guided Robot-Assisted Surgery and Interventions** (2022, Proceedings of the IEEE). Mechanism: task-specific perception, modeling, or control pipeline.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; plastic or damage accumulation is outside the task state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
8. **Learning-Based MPC With Safety Filter for Constrained Deformable Linear Object Manipulation** (2024, IEEE Robotics and Automation Letters). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; bending/twist history can be ignored once centerline geometry is observed; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
9. **Optimal Cosserat-based deformation control for robotic manipulation of linear objects** (2023, venue not recorded). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; plastic or damage accumulation is outside the task state; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
10. **Path planning for deformable linear objects** (2006, IEEE Transactions on Robotics). Mechanism: motion planning with a deformable object representation.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
11. **Robotic Manipulation of Sperm as a Deformable Linear Object** (2022, IEEE Transactions on Robotics). Mechanism: learned dynamics, policy, or latent representation.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; training trajectories cover the latent material memories seen at test time; history can be compressed by the learned recurrent or latent state without explicit tests; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
12. **Electronic Skin: Recent Progress and Future Prospects for SkinAttachable Devices for Health Monitoring, Robotics, and Prosthetics** (2019, Advanced Materials). Mechanism: learned dynamics, policy, or latent representation.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; training trajectories cover the latent material memories seen at test time; history can be compressed by the learned recurrent or latent state without explicit tests; local contact readings identify global retained strain
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
13. **3D printing using concrete extrusion: A roadmap for research** (2018, Cement and Concrete Research). Mechanism: task-specific perception, modeling, or control pipeline.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
14. **Elastically deformable models** (1987, ACM SIGGRAPH Computer Graphics). Mechanism: force/tactile perception and feedback.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; local contact readings identify global retained strain
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
15. **Hydraulic hydrogel actuators and robots optically and sonically camouflaged in water** (2017, Nature Communications). Mechanism: force/tactile perception and feedback.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; local contact readings identify global retained strain; plastic or damage accumulation is outside the task state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
16. **Asymmetric elastoplasticity of stacked graphene assembly actualizes programmable untethered soft robotics** (2020, Nature Communications). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
17. **Manipulating deformable objects by interleaving prediction, planning, and control** (2020, The International Journal of Robotics Research). Mechanism: physics simulation or differentiable deformable model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; calibrated simulation parameters remain valid after repeated loading; path-dependent wear can be represented by fixed parameters; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
18. **Dynamic Modeling and Control of Deformable Linear Objects for Single-Arm and Dual-Arm Robot Manipulations** (2022, IEEE Transactions on Robotics). Mechanism: physics simulation or differentiable deformable model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; calibrated simulation parameters remain valid after repeated loading; path-dependent wear can be represented by fixed parameters; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
19. **Spins in few-electron quantum dots** (2007, Reviews of Modern Physics). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; bending/twist history can be ignored once centerline geometry is observed
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history
20. **Simulation of object and human skin formations in a grasping task** (1989, venue not recorded). Mechanism: history-dependent material or hysteresis model.
   Hidden assumption: instantaneous geometry is a Markov state; rest shape and material parameters are fixed during the episode; local contact readings identify global retained strain; history variables can be compensated locally without changing the planner state
   Leaves open: a robot-control formulation where material memory is an explicit state variable, the controller can spend actions to write/erase that state, and experiments isolate identical visible geometry with different retained material history

## Interim Takeaway

The strongest direction is not a larger policy, dataset, or benchmark. The field repeatedly changes geometry representations, sensors, simulators, and learning algorithms while keeping material history implicit or local. The paper should make material memory the central mechanism and prove/demonstrate that two states with identical visible geometry can require different robot actions.
