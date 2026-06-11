# Hostile Prior Work Set

This is the set that most strongly competes with the thesis that compliance is task context inferred through action.

## Core threats
1. Static compliance/material estimation papers.
2. Tactile property inference for grasp adaptation.
3. Impedance/admittance control and variable stiffness manipulation.
4. Compliance-aware assembly and insertion.
5. Deformable object manipulation and shape servoing.
6. Human softness/compliance perception work that suggests compliance is context-sensitive, but outside robotics.

## Representative hostile papers
- **Learning Object Compliance via Young's Modulus from Single Grasps using Camera-Based Tactile Sensors**
  - Direct threat: compliance as a scalar object attribute.
- **Tactile-sensing-based robotic grasping stability analysis**
  - Direct threat: tactile signals already predict a task-relevant binary outcome.
- **DeliGrasp**
  - Direct threat: object property inference plus downstream semantic usage.
- **RMPs for Safe Impedance Control in Contact-Rich Manipulation**
  - Direct threat: compliance as a structured control object, not a latent context.
- **A Contact Model based on Denoising Diffusion to Learn Variable Impedance Control for Contact-rich Manipulation**
  - Direct threat: learn a richer contact model to drive adaptive control.
- **Learning Robotic Assembly by Leveraging Physical Softness and Tactile Sensing**
  - Direct threat: softness already matters for assembly.
- **In-Hand Manipulation of Unknown Objects with Tactile Sensing for Insertion**
  - Direct threat: contact history already informs insertion policies.
- **Reactive Diffusion Policy: Slow-Fast Visual-Tactile Policy Learning for Contact-Rich Manipulation**
  - Direct threat: tactile/visual history can drive contact-rich policy learning.
- **PolyTouch: A Robust Multi-Modal Tactile Sensor for Contact-Rich Manipulation Using Tactile-Diffusion Policies**
  - Direct threat: improved tactile observability may mask the real abstraction issue.
- **PlasticineLab / deformable manipulation suites**
  - Direct threat: deformability is treated as the main state variable.

## Why they are hostile
- They already claim compliance, softness, or contact richness matters.
- They already use tactile and force signals.
- Several already adapt the controller to contact state.
- They therefore make any naive "compliance matters" paper non-novel.

## What they do not settle
- Whether compliance should be modeled as task context rather than an object property.
- Whether action history is the causal variable that resolves ambiguity.
- Whether downstream behavior should change because the latent context changes, not just because a scalar estimate changes.

## Best attack surface
The cleanest attack is to show that the same object can induce different effective compliance under different subtasks or action regimes, and that object-only estimators fail exactly there.
