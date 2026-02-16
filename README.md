# Prompt-to-SQL Challenge

## Overview

This project provides a baseline Natural Language → SQL engine.

The system converts a natural language question into an SQL query
and executes it on a provided database.

However, the current implementation contains logical issues.

The SQL runs successfully, but the returned results may be incorrect.

Your task is to:

1. Run the project.
2. Observe the generated SQL and output.
3. Identify the logical problems in the SQL generation algorithm.
4. Fix or improve the algorithm to produce accurate results.


--------------------------------------------------

## Project Structure

data/
    database.db        (pre-filled database)
    schema.sql
    sample_queries.json

src/
    main.py
    nl2sql/
        sql_generator.py
        query_executor.py


--------------------------------------------------

## Setup

Install dependencies:

pip install -r requirements.txt


--------------------------------------------------

## How to Run

Run the main program:

python src/main.py


--------------------------------------------------

## Expected Behaviour

When running the program:

1. A natural language query will be converted into SQL.
2. The SQL query will execute successfully.
3. Results will be displayed.

Note:

The output may NOT be correct.

Participants must analyse and fix the algorithm.


--------------------------------------------------

## Challenge Goal

- Ensure SQL generation is semantically correct.
- Avoid logical errors such as incorrect joins or aggregation issues.
- Improve accuracy without breaking execution.
