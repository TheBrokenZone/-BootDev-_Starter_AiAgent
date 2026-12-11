import os

"""This function will write a specified message into a specified file, relative to the current working directory. If the file and the path to it do not exist yet, they will be created.

Parameters:
	workingDirectory    str    The name of the current working directory.
	filePath    str    The relative filepath of a file that will be written to.
	content    str    The content that will be written into the specified file.

Return:
	returnMsg    str    Either an error message if something went wrong, or a success message indicating how many characters were written into the file.
"""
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

schema_writeFile = {
	"type": "function",
	"function": {
		"name": "write_file",
		"description": "A function that will write a specified message into a specified file, relative to the current working directory.",
		"parameters": {
			"type": "object",
			"properties": {
				"filePath": {
					"type": "string",
					"description": "The filepath to a file that will be written into, relative to the current working directory. If the directories leading to the file or the file itself do not already exist, they will be automatically created.",
				},
				"content": {
					"type": "string",
					"description": "Text that will be written to a file.",
				},
			},
			"required": ["filePath", "content"],
		},
	},
}
