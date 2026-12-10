import os
import subprocess

def runPythonFile(workingDirectory: str, filePath: str, args: list[str] | None = None) -> str:
	returnMsg: str = ""

	try:
		wdPath = os.path.abspath(workingDirectory)
		fullPath = os.path.normpath(os.path.join(wdPath, filePath))

		if (not (os.path.commonpath([wdPath, fullPath]) == wdPath)):
			returnMsg = f'Error: Cannot execute "{filePath}" as it is outside the permitted working directory'
		elif (not (os.path.isfile(fullPath))):
			returnMsg = f'Error: "{filePath}" does not exist or is not a regular file'
		elif (filePath[-3:] != ".py"):
			print(f"\n\tChecked {filePath[-3:]} against .py")
			returnMsg = f'Error: "{filePath}" is not a Python file'
		else:
			command: list[str] = ["python", fullPath]
			if (args is not None):
				command.extend(args)

			completeProcess = subprocess.run(command, cwd=wdPath, capture_output=True, text=True, timeout=30)

			if (completeProcess.returncode != 0):
				returnMsg += f"Process exited with code {completeProcess.returncode}; "
			if ((completeProcess.stdout == None) and (completeProcess.stderr == None)):
				returnMsg += f"No output produced; "
			else:
				returnMsg += f"STDOUT: {completeProcess.stdout}; STDERR: {completeProcess.stderr}; "

	except Exception as e:
		returnMsg = f"Error: executing Python file: {e}"

	return returnMsg
