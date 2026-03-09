from dotenv import load_dotenv

from functions.get_file_content import get_file_content

load_dotenv()

test_input = [
    # ("Result for lorem.txt:", "calculator", "lorem.txt"),
    ("Result for main.py:", "calculator", "main.py"),
    ("Result for pkg/calculator:", "calculator", "pkg/calculator.py"),
    ("Result for /bin/cat:", "calculator", "/bin/cat"),
    ("Result for pkg/does_not_exist.py:", "calculator", "pkg/does_not_exist.py"),
]

for test in test_input:
    print(f"{test[0]}")
    result = get_file_content(test[1], test[2])
    if result:
        print(f"  {result}")
