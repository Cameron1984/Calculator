CALCULATOR

## Calculator ##
- A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do ##
- Add, subtract, multiply and divide two numbers; display the result.

## How to use it ##
- Enter first number when prompted
- Enter operation (+ - * /) 
- Enter second number 

## How to run it ##
- Run: ./run.sh

## Development Environment ##
- Project uses python3 and pytest for testing
- Enter SCCM4910 venv: source /opt/python-venv/sccm-4910/bin/activate

## Install Test Dependencies ##
- Install pytest: python3 -m pip install -r requirements-dev.txt

## Run Tests ##
- Run: ./check.sh

## Checking Results ## 
- Expect 5 passed tests, 0 failed tests
- Check status using "echo $?"
- Ecxpect echo check to return 0 if all test passed, 1 if a test failed, 5 means no tests were collected, any other results are liekly due to setp errors.

## Acceptance Criteria ##
- The calculator supports addition, subtraction, multiplication and division.
- Whitespace is stripped from the inputs.
- A successful calculation returns a tuple containing - ("OK", result, "").
- Unsupported operations return UNKNOWN_OPERATION.
- Invalid operands return INVALID_NUMBER.
- Division by 0 returns DIVISION_BY_ZERO error.
- Errors are checked for in the required order - (UNKNOWN_OPERATION -> INVALID_NUMBER -> DIVISION_BY_ZERO).

## Pre-Commit Hook ##
- The calculator project uses a Git pre-commit hook to run the test suite automatically before a commit is accepted. The hook calls check.sh, which run the projects pytests

- Pre-requisits for pre-commit hook:
    - Python3 must be installed
    - Project dependencies must be installed using pip install -r requirements-dev.txt

- Installing hooks:
    - Once inside the repository run commands:
        - git config core.hooksPath hooks
        - chmod +x hooks/pre-commit 

- Expected Results:
    - If all tests pass, the commit is allowed
    - If any tests fail, the commit is blocked

## Container Build Commands ##
- Image Tag: calculator-batch:v1 
- Build Command: docker build -t calculator-batch:ci .
- Run Commands: 
    - Normal Batch: docker run --name calculator-normal calculator-batch:v1 python      
                    batch_runner.py data/normal.csv results.csv
    - Mixed Batch: docker run --name calculator-mixed calculator-batch:v1 python 
                   batch_runner.py data/mixed.csv results.csv
- Copy results to a location outside the container
    - Normal Batch: docker cp calculator-normal:/app/results.csv evidence/ 
                    docker-normal-results.csv
    - Mixed Batch: docker cp calculator-mixed:/app/results.csv evidence/
                   docker-mixed-results.csv

## Smoke Tests ##
- The smoke test chekcs that the containerised batch runner produces the expected output 
- Docker must be running image with the tag calculator-batch:ci
- Run Command: ./smoke.sh
- Expected Result: DOCKER SMOKE CHECK PASSED
- If results produced by the batch runner do not match the expected output the script will fail





