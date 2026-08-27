# Naukri.com Automation Script

Simple Playwright script that searches for QA Automation jobs on Naukri.com, applies filters (experience, location, hybrid), and checks the results.

## How to run it

1. Create a virtual environment and activate it:
```
python -m venv venv
venv\Scripts\activate
```

2. Install what you need:
```
pip install -r requirements.txt
```

3. Run the test:
```
pytest first_case.py -v -s
```

That's it. A browser window will pop up and run through the search automatically.

## Note
If you get `ModuleNotFoundError: No module named 'playwright'`, it just means your venv isn't activated or the packages weren't installed in it. Run step 2 again after activating the venv.