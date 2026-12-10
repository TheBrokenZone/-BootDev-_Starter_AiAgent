from functions.runPythonFile import runPythonFile

print(runPythonFile("calculator", "main.py"))
print(runPythonFile("calculator", "main.py", ["3 + 5"]))
print(runPythonFile("calculator", "tests.py"))
print(runPythonFile("calculator", "../main.py"))
print(runPythonFile("calculator", "nonexistent.py"))
print(runPythonFile("calculator", "lorem.txt"))
