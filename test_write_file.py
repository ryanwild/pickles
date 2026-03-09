from functions.write_file_content import write_file

test_input = [
    (
        "Result for lorem.txt:",
        "calculator",
        "lorem.txt",
        "wait, this isn't lorem ipsum",
    ),
    (
        "Result for pkg/morelorem.txt:",
        "calculator",
        "pkg/morelorem.txt",
        "lorem ipsum dolor sit amet",
    ),
    (
        "Result for /tmp/temp.txt:",
        "calculator",
        "/tmp/temp.txt",
        "this should not be allowed",
    ),
]

for test in test_input:
    status, working_dir, filename, content = test
    print(status)
    result = write_file(working_dir, filename, content)
    if result:
        print(f"  {result}")
