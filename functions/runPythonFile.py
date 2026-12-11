import os
import subprocess

"""This function will run a specified Python file. Arguments for that file can also be provided.

Parameters:
	workingDirectory    str    The name of the current working directory.
	filePath    str    The relative filepath of a Python file to be ran.
	args    list[str]    An optional list of parameters that will be passed to the chosen file. Is None by default.

Return:
	returnMsg    str    Either an error message if something went wrong in this file, or a string with some information about what happened when running the specified file.
"""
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

schema_runPythonFile = {
	"type": "function",
	"function": {
		"name": "run_python_file",
		"description": "This function will run a specified Python file, relative to the current working directory. Arguments to be passed to the specified file may optionally be provided.",
		"parameters": {
			"type": "object",
			"properties": {
				"filePath": {
					"type": "string",
					"description": "The filepath of a Python file to be ran, relative to the current working directory.",
				},
				"args": {
					"type": "array whose items are strings",
					"description": "An optional array of strings that contains arguments to be passed on to a Python file.",
				},
			},
			"required": ["filePath"],
		},
	},
}
