# Design of Intelligent Systems Software - Lab Assignments

This repository contains the lab assignments for the "Design of Intelligent Systems Software" course. All projects are built in Python, use `unittest` for testing, and are validated by a GitHub Actions CI/CD pipeline.

## Repository Structure
- `lab1/` — OOP Fundamentals (3D Vector & Polynomial)
- `lab2/` — Large-Scale OOP Project (Pharmaceutical Distribution)
- `lab3/` — Large-Scale OOP Project (Online Learning Platform)

## Build & Test
To run tests and check coverage locally (example for Lab 2):
```bash
cd lab2/Pharma_Distribution
python -m coverage run --source=src -m unittest discover -s tests -p "test_*.py"
python -m coverage report -m