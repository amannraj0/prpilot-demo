# prpilot-demo

A small checkout library (Python) used to demonstrate [PR Pilot](https://github.com/amannraj0/PRPilot), an agentic code reviewer for GitHub.

Open a pull request here and PR Pilot will read the diff, look around the code, run the tests in a sandbox and comment on the lines that are wrong. See the open and closed pull requests for real examples.

Amounts are integer paise (1 rupee = 100 paise). Tests: `python -m unittest discover -s tests -t .`
