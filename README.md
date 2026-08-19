\# Physics-Based Multi-Objective Optimization of a Quadruped Robot Leg



\## Project Overview



This project develops a reproducible physics-based computational model

for the SvanM2 two-link quadruped robot leg.



The objective is to evaluate the effect of leg geometry and knee

transmission ratio on force capability, workspace, actuator torque

requirements and moving leg mass.



The project follows the research-based technical assessment provided

for the quadruped leg optimization problem.



\---



\## Baseline Parameters



| Parameter | Symbol | Value | Unit |

|---|---:|---:|---|

| Robot mass | mr | 13.0 | kg |

| Torso length | Lt | 0.400 | m |

| Thigh length | l1 | 0.190 | m |

| Shank length | l2 | 0.175 | m |

| Total leg length | L | 0.365 | m |

| Transmission ratio | gamma | 2.0 | - |

| Peak actuator torque | tau\_max | 11.92 | Nm |

| Gravity | g | 9.81 | m/s^2 |



\---



\## Model



The leg is represented as a planar two-link serial mechanism.



The joint coordinates are:



q = \[q1, q2]



where:



\- q1 = hip/thigh angle

\- q2 = relative knee angle



The foot position is calculated using forward kinematics:



x = l1 cos(q1) + l2 cos(q1 + q2)



y = l1 sin(q1) + l2 sin(q1 + q2)



The analytical Jacobian is verified using central finite differences.



\---



\## Dynamics



The rigid-body dynamics are represented by:



tau = M(q) q\_ddot + C(q,q\_dot) q\_dot + g(q)



The implementation includes:



\- mass matrix M(q)

\- Coriolis/centrifugal contribution

\- gravity vector

\- link masses

\- link centre-of-mass locations

\- link inertias



The mass matrix is checked for symmetry and positive definiteness.



\---



\## Transmission



The baseline knee transmission ratio is:



gamma = 2



The current computational convention is:



tau\_actuator = tau\_joint / gamma



and therefore:



tau\_joint = gamma \* tau\_actuator



The actuator torque is checked against:



tau\_max = 11.92 Nm



\---



\## Optimization



The optimization evaluates candidate combinations of:



\- thigh length

\- shank length

\- knee transmission ratio



The current design domain follows the assignment:



\- thigh lengths: 0.190, 0.208 and 0.240 m

\- total leg length: 0.35 to 0.45 m

\- transmission ratio: 1.0 to 2.0



The evaluated objectives are:



1\. Maximize foot-force capability

2\. Maximize usable workspace

3\. Minimize actuator torque demand

4\. Minimize moving leg mass



The optimization uses Pareto dominance rather than reducing all

objectives to a single arbitrary weighted sum.



A recommended design is selected from the Pareto set using an explicit

normalized preference rule.



\---



\## Verification



Automated physics tests are included in:



tests/test\_physics.py



The current verification suite checks:



\- forward kinematics

\- analytical versus finite-difference Jacobian

\- mass matrix symmetry

\- mass matrix positive definiteness

\- gravity behaviour

\- transmission round-trip consistency

\- actuator torque limit



Current test result:



11 tests passed.



\---



\## Results



Machine-readable results are stored in:



results/



Important files include:



\- optimization\_results.csv

\- pareto\_front.csv

\- pareto\_designs.csv

\- baseline\_vs\_optimized.csv

\- optimization\_convergence.csv

\- workspace\_analysis.csv

\- workspace\_force.csv

\- final\_results.csv



Generated figures are stored in:



figures/



Important figures include:



\- angle\_vs\_torque.png

\- force\_capability\_workspace.png

\- usable\_workspace.png

\- pareto\_force\_vs\_mass.png

\- pareto\_force\_vs\_torque.png

\- optimization\_convergence.png



\---



\## Reproducibility



Run commands from the project root.



\### Jacobian verification



```bash

python -m src.metrics.numerical\_verification


