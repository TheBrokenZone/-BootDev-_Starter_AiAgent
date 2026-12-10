from functions.getFileContent import getFileContent

testList: list[tuple[str, str]] = [
	("calculator", "lorem.txt"),
	("calculator", "main.py"),
	("calculator", "pkg/calculator.py"),
	("calculator", "/bin/cat"),
	("calculator", "pkg/does_not_exist.py"),
]

testResult: str = getFileContent(testList[0][0], testList[0][1])
print(f"lorem.txt length: {len(testResult)}\nlorem.txt truncated: {'truncated' in testResult}")

for test in testList:
	testResult: str = getFileContent(test[0], test[1])
	print(testResult)
