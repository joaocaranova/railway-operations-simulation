# Railway Operations Simulation

![Python](https://img.shields.io/badge/Python-132538?style=for-the-badge&logo=python&logoColor=white)
![Algorithms](https://img.shields.io/badge/Algorithms-00858A?style=for-the-badge)
![Data Structures](https://img.shields.io/badge/Data_Structures-132538?style=for-the-badge)
![CSV](https://img.shields.io/badge/CSV-00858A?style=for-the-badge)
![Simulation](https://img.shields.io/badge/Simulation-132538?style=for-the-badge)

## Project Overview

Academic project developed for the Algorithms and Data Structures course at IPLUSO — Instituto Politécnico da Lusofonia, as part of the Higher Professional Technical Course in IT Applications for Data Science.

The project simulates railway station operations using Python, applying algorithms and data structures to manage train movements, passenger processing, ticket office queues and operational constraints.

The simulation processes structured CSV input files and generates output files containing operational results and detected errors.

## Main Features

- Railway arrival and departure simulation
- Train parking management using a stack (LIFO)
- Ticket office management using a queue (FIFO)
- Passenger processing and departure allocation
- VIP seat availability management
- Time-based operational calculations
- Detection of overlapping consecutive train movements
- Detection of parking capacity limitations
- Passenger relationship queries
- Automated CSV output generation
- Operational error logging

## Data Structures

| Structure | Application |
|---|---|
| Stack (LIFO) | Train parking and departure management |
| Queue (FIFO) | Passenger processing at the ticket office |
| Lists | Storage and processing of records |
| Dictionaries | Simulation parameters, seat availability and passenger relationships |
| Sets | Passenger information display and membership management |
| Classes and Objects | Representation of passengers, trains and railway movements |

## Input Data

Each simulation scenario contains five CSV files.

| File | Description |
|---|---|
| parametros.csv | Simulation parameters, capacity and operational timings |
| parque.csv | Initial train parking configuration |
| passageiros.csv | Passenger arrivals and relationships |
| viagens.csv | Scheduled railway arrivals and departures |
| questoes_seguidores.csv | Queries about passenger relationships |

## Simulation Scenarios

| Scenario | Description |
|---|---|
| problema_simples | Basic railway operations and passenger processing |
| problema_complexo | More complex scheduling and operational conflicts |
| problema_teste | Additional scenario covering capacity limitations and movement conflicts |

The repository includes both generated outputs and reference example outputs.

## Output Data

| File | Description |
|---|---|
| parque.csv | Final train parking status |
| passageiros.csv | Passenger departure allocation |
| viagens.csv | Processed railway movements |
| placar.csv | Passenger information display timeline |
| questoes_seguidores.csv | Boolean results of passenger relationship queries |
| erro.txt | Detected operational errors |

The original simple scenario contains no logged errors, while the complex and test scenarios include operational conflicts and capacity-related errors.

## Project Architecture

    Projeto_AED/
    ├── core/
    │   ├── __init__.py
    │   ├── functions.py
    │   ├── read.py
    │   ├── setup.py
    │   └── write.py
    ├── Input/
    │   ├── problema_simples/
    │   ├── problema_complexo/
    │   └── problema_teste/
    ├── Output/
    ├── main.py
    └── nome_do_problema.txt

| Module | Responsibility |
|---|---|
| main.py | Application entry point and simulation workflow |
| setup.py | Classes and data structure definitions |
| read.py | CSV input processing |
| functions.py | Simulation algorithms and operational logic |
| write.py | CSV output generation |

## Skills Demonstrated

- Python Programming
- Algorithms and Data Structures
- Object-Oriented Programming
- Stack and Queue Implementation
- Structured Data Processing
- CSV File Handling
- Data Filtering and Transformation
- Time-Based Calculations
- Conditional Logic
- Error Handling and Logging
- Modular Software Architecture
- Scenario-Based Testing

## How to Run

1. Install Python 3.
2. Open a terminal inside the `Projeto_AED` directory.
3. Select a simulation scenario in `nome_do_problema.txt`.
4. Run:

       python main.py

5. Consult the generated files in the corresponding `Output/` directory.

The project uses the Python standard library and does not require external dependencies.

Running the simulation regenerates the output files for the selected scenario.

## Language

The original source code, comments, datasets and output files are written in European Portuguese (PT-PT).

All original academic files have been preserved. This README provides an English overview for international accessibility.

## Portfolio

**João Cara Nova**

Data Science Student | IPLUSO | 2026

[LinkedIn](https://www.linkedin.com/in/joaocaranova) · [GitHub](https://github.com/joaocaranova)
