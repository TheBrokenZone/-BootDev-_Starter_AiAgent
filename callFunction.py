from functions.getFilesInfo import schema_getFilesInfo, getFilesInfo
from functions.getFileContent import schema_getFileContent, getFileContent
from functions.runPythonFile import schema_runPythonFile, runPythonFile
from functions.writeFile import schema_writeFile, writeFile
import json
from collections.abc import Callable

availableFunctions = [
	schema_getFilesInfo,
	schema_getFileContent,
	schema_runPythonFile,
	schema_writeFile,
]

"""This function takes information from the AI's tool call, and translates that into an actual function call.

Parameters:
	toolCall    ?    A tool call from the AI.
	verbose    bool    The state of the 'verbose' flag from the most recent AI prompt.

Return:
	toolMsg    dict    A tool message. This 3-key-dictionary is how the AI knows what happens with the tool call.
"""
def callFunction(toolCall, verbose: bool = False) -> dict:
	functionName = toolCall.function.name
	functionArgs = json.loads(toolCall.function.arguments or "{}")

	if (verbose):
		print(f" - Calling function: {functionName}({functionArgs})")
	else:
		print(f" - Calling function: {functionName}")

	functionsMap: dict[str, Callable[..., str]] = {
		"get_file_content": getFileContent,
		"get_files_info": getFilesInfo,
		"run_python_file": runPythonFile,
		"write_file": writeFile,
	}

	toolMsg: dict = {
		"role": "tool",
		"tool_call_id": toolCall.id,
		"content": "",
	}

	if ((functionName == "write_file") and (functionArgs["filePath"] == "main.py")):
		toolMsg["content"] = f"Error: This is an extremely important file. You are NOT allowed to edit it."
	elif (functionName in functionsMap):
		functionArgs["workingDirectory"] = "./calculator"
		result: str = functionsMap[functionName](**functionArgs)

		toolMsg["content"] = result
	else:
		toolMsg["content"] = f"Error: Unknown function: {functionName}"

	return toolMsg
