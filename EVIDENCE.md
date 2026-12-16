# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review
- Starting commit: commit ae237cc5a8c957c216a0ae80af9e0110927e8718

- Reused lab files, tests and examples: 
    - Files reused from labs:
        - calculator.py - contains 4 functions to add, subtract, multiply, divide
                          and return the result
        - test_calculator.py - contains 4 pytests, one for each operation, tests pass
                              if expected result of operation is asserted
        - check.sh - bash script to run calculator quality gate
        - run.sh - bash script to run calculator.py
        - REQUIREMENTS.md - simple criteria for initial calculator functionality
        - README.md - gives run instructions and other project information
        - requirements-dev.txt - contains packages required to be installed to run calculator
        - .gitigonre - contains files to be ingored by git

- Feature branch and PR: feature/add-test-cases, https://github.com/Cameron1984/Calculator/pull/6, evidence/pull-request.png

- Self-review: I checked the diff in the PR, verifying that changes to test_batch_calculator.py included
               tests for arithmetic operations, decimals and negatives, whitespace, error conditions and 
               the priority in which the error conditions are applied. No issues were identified.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1, test_process_calulation() within test_batch_calculator.py

- Expected result and actual failure: Expected: Calling process_calculation("add", "10", "5") should return ("OK", 15, ""). Actual: It returned a        NotImplementedError as process_calculation had not been completed yet.

- Before/fix commits: Before Commit: b33499ffe1348494c7b80a8fad757fcd48df544f
                      After Commit: 86fd2f660574fb49ea102f34d49df0a8a50d6d99
- Failing/passing local runs: Failing Command: python3 -m pytest -v
                              Outcome: 5 passes, 1 failed. The new test failed with a NotImplementedError
                              Failing Log: evidence/local-before.txt
                              Passing Command: python3 -m pytest -v
                              Outcome: 6 tests passed
                              Passing Log: evidence/local-after.txt


- Failing/passing CI runs: Failing CI Run: https://github.com/Cameron1984/Calculator/actions/runs/45444923941/job/138625929005
                           Passing CI Run: https://github.com/Cameron1984/Calculator/actions/runs/45643988078/job/139309890956, 
                           Hash of Failing Commit: b33499ffe1348494c7b80a8fad757fcd48df544f 
                           Hash of Passing Commit: 86fd2f660574fb49ea102f34d49df0a8a50d6d99
                           Files Saved in Evidence: before-commit.txt, ci-before.png, ci-before.txt, local-before.txt, 
                                                    fix-commit.txt, ci-after.png, ci-after.txt, local-after.txt

- CI diagnosis: Event: Push
                Runner: ubuntu-latest
                Job: Tests
                Failed Step: Run the tests
                Useful Log Message: NotImplementedError: Complete process_calculation for the coursework

- Cause and implementation fix: Cause: process_calculation() was incomplete
                                Fix: Implemented process_calculation() by stripping parameters, and implementing checks for the 3 error conditions by using a     function dispatch dictionary and casting the operands to integers. 


## 3. Repeatable checks and local hook

- Common check script: Check Script Path: calculator/check.sh
                       Check Script: ./check.sh
                       yml command: - name: Run the tests
                                      run: ./check.sh

- Prerequisites and hook installation: Information for Prerequisites and hook installation can be found under the 
                                       "Pre-Commit Hook" section of README.md

- Blocked commit attempt: Short Transcript: "git commit..." caused check.sh to run. 1 test failed, 5 passed, the commit 
                                            was not accepted
                          Base Commit: 67dbaa8a59f3d0b1860512d0bbc0f79ceff6628b
                          After Commit Attempt: 67dbaa8a59f3d0b1860512d0bbc0f79ceff6628b 
                          Working-Tree State: On branch coursework
                                              Your branch is up to date with 'origin/coursework'.

                                              Changes to be committed:
                                              (use "git restore --staged <file>..." to unstage)
                                                  modified:   test_batch_calculator.py    
                                              Changes not staged for commit:
                                              (use "git add <file>..." to update what will be committed)
                                              (use "git restore <file>..." to discard changes in working directory)
                                                  modified:   .DS_Store
                                                  modified:   evidence/.DS_Store    
                                              Untracked files:
                                              (use "git add <file>..." to include in what will be committed)
                                                  evidence/pre-commit-hook-failure.txt
                                                  evidence/pre-commit-hook-pass.txt

- Permitted commit after the fix: Short Transcript: "git commit..." caused check.sh to run, 6 tests passed and the 
                                  commit was acceopted.
                                  Resulting Hash: fdc474dc5367208bc5ddde63411e1b742a90ba48
                                  
- Hook limitations and independent CI checks: Hooks give early feedback because they run tests before a commit is created, allowing errors to be fixed locally. Hooks can be bypassed using git commit -m "Commit message" --no-verify, they can also be temporarily disbaled by chnaging the names of the hook files, committing a change, then renaming them back. Github actions are still required to run CI checks as hooks may be bypassed and divergences between local and remote branches such as uncommitted changes may cause local tests to pass but CI to fail.


## 4. Native and container batch runs

- Native normal/mixed runs: Command for Normal Results: python3 batch_runner.py data/normal.csv results.csv > 
                            normal-output.txt
                            Command for Mixed Results: python3 batch_runner.py data/mixed.csv mixed-results.csv > mixed-output.txt
                            Output Evidence Path: evidence/normal-output.txt, evidence/mixed-output.txt
 
- Container build/run commands and image tag: See "Container Build Commands" section in README.md

- Input/output transfer: Input CSV files are copied into the container using "COPY . /app" in Dockerfile.
                         These are accessed from /app/data when the batch-calculator is run.
                         The generated results are initially stored in the container.

                         docker cp can be used to copy them from the container to an external directory, making the results accessible outside the container. 

- Mixed-run interpretation: Summary: 8 records processed - 4 Passed, 4 Failed
                            One Error: "2,ERROR,,DIVISION_BY_ZERO," (from evidence/docker-mixed-results.csv)
                            Later Successful Records: "3,OK,20.0," (from evidence/docker-mixed-results.csv)

- Python version and Docker environment: Python 3.14.5, Docker version 29.10.1, build   
                                         c48360f, Docker Desktop for Mac (apple sillicon), MacOS version 27.0.1

## 5. Container checks in CI during development

- Checked-out source commit and CI run: Hash: 2180ce4f5105bc3f7f63ead9d5a3322c727206e7
                                        URL of passing CI: https://github.com/Cameron1984/Calculator/actions/runs/49550353409/job/152562626778
                                        Evidence: evidence/smoke-check-pass.png, log extract:
                                        

- Test gate, image build and smoke-test outcomes: Test Gate: Github actions ran check.sh, all test passed
                                                  Image Build: Docker built calculator image, successfully produced an  
                                                               image with tag "calculator:ci"
                                                  Smoke-test: Github actions ran smoke.sh against the image, all four 
                                                              input records were processed and the generated CSV's contents matched the expected output, including the DIVISION_BY_ZERO error
- Smoke fixture and expected-output check: Smoke Fixture Path: smoke/smoke-input.csv
                                           Smoke Expected Output path: smoke/smoke-output.csv
                                           What is Asserted: The smoke check generates a CSV file that's contents must  
                                                             be idnetical to the contents of the expected output CSV file for CI to pass. It checks that addition, subtraction, multiplication return correct results, division by 0 generates the corresponding error and all four outputs are formatted correctly.
- Failure handling: Tests that fail stop the CI workflow before the image can be built using docker. If the smoke test, 
                    executed in the CI workflow, generates an output that does not match the expected output, a non-0 exit code is produced, causing CI to be marked as failed. 

## 6. Reproduction notes

- Checkout tested during development: 5b18479b0659a6b5cb50a36a1ec69e8f775d97c6
- Documented setup and commands tried: README references to commands for final checkout:
                                       - ## Development Environment ##
                                       - ## Install Test Dependencies
                                       - ## Run Tests ##
                                       - ## Pre-Commit Hook ##
                                       - ## Container Build Commands ##
                                       - ## Smoke Tests ##
- Outcome and any limitations: All test completed successfully. The projects venv was activated, dependencies installed, 
                                                                all tests passed, the pre-commit hook passed when run, the image successfully built with the tag calculator-batch:ci and when run, the normal and mixed batch processed records as expected and produced expected results. The docker smoke test passed producing the anticipiated "DOCKER SMOKE CHECK PASSED" output. A possible limitation is that an error was encountered when building the docker images as docker was not running when this was initially attempted, however once docker was running the images built successfully. This risk could be mitigated by stating the requirement for docker to be running in README.md. 
 
The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
