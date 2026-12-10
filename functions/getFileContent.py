import os
from config import MAX_CHARACTERS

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
