# Crab
It's crabbing

# Crab - Learning Roadmap

## Goal

Build a robot simulator that evolves from a manually controlled robot into an autonomous and eventually AI-driven agent.

The project drives the learning.

---

# Phase 1 - Robot Mechanics

## Learning

- [ ] Classes
- [ ] Objects
- [ ] Attributes
- [ ] Methods

## Deliverables

- [x] Create Robot class
- [x] Add x position
- [x] Add y position
- [ ] Add direction
- [X] Implement move_forward()
- [X] Implement move_backward()
- [X] Implement turn_left()
- [X] Implement turn_right()

## Success Criteria

- [X] Robot can move
- [ ] Robot can rotate
- [X] Position updates correctly

---

# Phase 2 - World

## Learning

- [ ] Composition
- [ ] Object interactions

## Deliverables

- [ ] Create Map class
- [ ] Add width
- [ ] Add height
- [ ] Place Robot inside Map

## Success Criteria

- [ ] Robot exists within a world
- [ ] World dimensions are defined

---

# Phase 3 - Testing (TDD)

## Learning

- [ ] pytest
- [ ] Unit testing
- [ ] Red → Green → Refactor

## Deliverables

- [ ] Test robot movement
- [ ] Test robot rotation
- [ ] Test position updates

## Success Criteria

- [ ] Core robot behavior is tested
- [ ] New features begin with tests

---

# Phase 4 - World Validation

## Learning

- [ ] Validation rules
- [ ] Domain constraints

## Deliverables

- [ ] Prevent movement outside map

## Success Criteria

- [ ] Robot cannot leave the map

---

# Phase 5 - Obstacles

## Learning

- [ ] Collision handling

## Deliverables

- [ ] Create Obstacle class
- [ ] Add obstacles to map
- [ ] Detect collisions

## Success Criteria

- [ ] Robot cannot cross obstacles

---

# Phase 6 - CrabBrain (First Autonomous Agent)

## Learning

- [ ] Separation of concerns
- [ ] Basic decision making

## Deliverables

- [ ] Create Brain class
- [ ] Create CrabBrain class

### CrabBrain Logic

- [ ] If wall ahead → turn right
- [ ] Otherwise → move forward

## Success Criteria

- [ ] Robot acts without user input
- [ ] Robot makes primitive decisions

---

# Phase 7 - Targets

## Learning

- [ ] Goal-oriented behavior

## Deliverables

- [ ] Create Target class
- [ ] Detect when target is reached

## Success Criteria

- [ ] Robot has an objective

---

# Phase 8 - Rendering

## Learning

- [ ] State visualization

## Deliverables

- [ ] Render map in terminal
- [ ] Render robot on map
- [ ] Render obstacles
- [ ] Render targets

## Success Criteria

- [ ] Simulation can be visualized

---

# Phase 9 - Map Generation

## Learning

- [ ] Random generation
- [ ] Simple algorithms

## Deliverables

- [ ] Create MapGenerator
- [ ] Random obstacles
- [ ] Random targets

## Success Criteria

- [ ] New maps can be generated automatically

---

# Phase 10 - Robot Memory

## Learning

- [ ] Sets
- [ ] State storage

## Deliverables

- [ ] Store visited cells
- [ ] Track robot history

## Success Criteria

- [ ] Robot avoids simple loops

---

# Phase 11 - Pathfinding

## Learning

- [ ] Graph theory
- [ ] Search algorithms

## Deliverables

### Breadth First Search

- [ ] Implement BFS

### Dijkstra

- [ ] Implement Dijkstra

### A*

- [ ] Implement A*

## Success Criteria

- [ ] Robot finds shortest routes
- [ ] Robot plans before moving

---

# Phase 12 - Refactoring & Architecture

## Learning

- [ ] SOLID principles
- [ ] Clean Architecture

## Deliverables

- [ ] Refactor Robot
- [ ] Refactor Map
- [ ] Refactor Brain
- [ ] Refactor Obstacles
- [ ] Refactor Targets

## Success Criteria

- [ ] Clear responsibilities
- [ ] Low coupling
- [ ] High cohesion

---

# Phase 13 - Sensors

## Learning

- [ ] Sensor abstraction

## Deliverables

- [ ] DistanceSensor
- [ ] ProximitySensor
- [ ] WallDetectionSensor

## Success Criteria

- [ ] Robot decisions use sensor data

---

# Phase 14 - Battery System

## Learning

- [ ] Resource management

## Deliverables

- [ ] Create Battery class
- [ ] Consume energy when moving
- [ ] Handle depleted battery

## Success Criteria

- [ ] Robot must manage energy

---

# Phase 15 - Multiple Robots

## Learning

- [ ] Multi-agent systems

## Deliverables

- [ ] Support multiple robots
- [ ] Collision avoidance
- [ ] Shared environment

## Success Criteria

- [ ] Several robots coexist correctly

---

# Phase 16 - Data Collection

## Learning

- [ ] Data logging
- [ ] Dataset creation

## Deliverables

- [ ] Record state
- [ ] Record actions
- [ ] Record outcomes
- [ ] Export CSV
- [ ] Export JSON

## Success Criteria

- [ ] Simulation data can be analyzed

---

# Phase 17 - Machine Learning

## Learning

- [ ] Features
- [ ] Predictions
- [ ] Scikit-Learn

## Deliverables

- [ ] Prepare training dataset
- [ ] Train first model
- [ ] Replace rule-based decisions

## Success Criteria

- [ ] Robot behavior can be learned

---

# Phase 18 - Reinforcement Learning

## Learning

- [ ] Rewards
- [ ] Policies
- [ ] Trial-and-error learning

## Deliverables

- [ ] Define reward system
- [ ] Train reinforcement learning agent
- [ ] Evaluate performance

## Success Criteria

- [ ] Robot improves through experience

---

# Project Milestones

- [x] Repository created
- [ ] Robot class
- [ ] Robot movement
- [ ] World / Map
- [ ] Tests
- [ ] Boundaries
- [ ] Obstacles
- [ ] CrabBrain
- [ ] Targets
- [ ] Rendering
- [ ] Map generation
- [ ] Memory
- [ ] BFS
- [ ] Dijkstra
- [ ] A*
- [ ] Sensors
- [ ] Battery
- [ ] Multiple robots
- [ ] Data collection
- [ ] Machine Learning
- [ ] Reinforcement Learning
- [ ] Robot uprising <= weird artifact from the LLM ? Surely not an attempt to create SkyNet