import os
from config import MAX_CHARACTERS

"""This is a function that reads and returns up to 10000 characters from a specified file.

Parameters:
	workingDirectory    str    The highest level directory able to be checked for files within.
	filePath    str    A relative filepath from the current working directory to a chosen file to read from.

Return:
	returnMsg    str    This can either be an error message, or up to the first 10000 characters from a file. An additional message is added to the end if the file had more characters than the max amount.
"""
def getFileContent(workingDirectory: str, filePath: str) -> str:
	returnMsg: str = ""

	try:
		wdPath: str = os.path.abspath(workingDirectory)
		fullPath: str = os.path.normpath(os.path.join(wdPath, filePath))
		fileContentStr: str = ""

		if (not (os.path.commonpath([wdPath, fullPath]) == wdPath)):
			returnMsg = f'Error: Cannot read "{fullPath}" as it is outside the permitted working directory'
		elif (not (os.path.isfile(fullPath))):
			returnMsg = f'Error: File not found or is not a regular file: "{fullPath}"'
		else:
			with open(fullPath, "r") as f:
				fileContentStr = f.read(MAX_CHARACTERS)
				if (f.read(1) != ""):
					fileContentStr += f'[...File "{fullPath}" truncated at {MAX_CHARACTERS} characters]'
			returnMsg = fileContentStr

	except Exception as e:
		returnMsg = f"Error: Unknown issue arose.\n\tMessage is: {e}"

	return returnMsg

schema_getFileContent = {
	"type": "function",
	"function": {
		"name": "get_file_content",
		"description": "A function that returns up to 10000 characters from a specified file, with the specified file being relative to the current working directory.",
		"parameters": {
			"type": "object",
			"properties": {
				"filePath": {
					"type": "string",
					"description": "Filepath of the file to read characters from, relative to the current working directory",
				},
			},
			"required": ["filePath"],
		},
	},
}
