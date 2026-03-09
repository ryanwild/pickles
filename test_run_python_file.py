from functions.run_python_file import run_python_file

test_input = [
    (
        "Result for running main.py:",
        "calculator",
        "main.py",
        None,
    ),
    (
        "Result for running main.py '3 + 5':",
        "calculator",
        "main.py",
        ["3 + 5"],
    ),
    (
        "Result for running tests.py:",
        "calculator",
        "tests.py",
        None,
    ),
    (
        "Result for running ../main.py:",
        "calculator",
        "../main.py",
        None,
    ),
    (
        "Results for running nonexistent.py:",
        "calculator",
        "nonexistent.py",
        None,
    ),
    (
        "Results for running lorem.txt:",
        "calculator",
        "lorem.txt",
        None,
    ),
]

for test in test_input:
    status, working_dir, filename, args = test
    print(status)
    result = run_python_file(working_dir, filename, args)
    if result:
        print(f"{result}")
