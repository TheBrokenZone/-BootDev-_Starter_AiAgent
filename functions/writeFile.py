import os

def writeFile(workingDirectory: str, filePath: str, content: str) -> str:
	returnMsg: str = ""

	try:
		wdPath = os.path.abspath(workingDirectory)
		fullPath = os.path.normpath(os.path.join(wdPath, filePath))

		if (not (os.path.commonpath([wdPath, fullPath]) == wdPath)):
			returnMsg = f'Error: Cannot write to "{filePath}" as it is outside the permitted working directory'
		elif (os.path.isdir(fullPath)):
			print(f"\n\tThe full path is: {fullPath}")
			returnMsg = f'Error: Cannot write to "{filePath}" as it is a directory'
		else:
			os.makedirs(os.path.dirname(fullPath), exist_ok=True)

			with open(fullPath, "w") as f:
				f.write(content)

			returnMsg = f'Successfully wrote to "{filePath}" ({len(content)} characters written)'

	except Exception as e:
		returnMsg = f"Error: Unknown issue arose.\nMessage is: {e}"

	return returnMsg
