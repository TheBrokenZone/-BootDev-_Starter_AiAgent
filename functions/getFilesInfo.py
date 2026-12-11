import os

"""A function that checks if a given directory is a subdirectory of the allowed working directory.

Parameters:
	workingDirectory    str    Effectively the highest level directory that the program will access. This is determined by the programmer, and is not sent in by the AI.
	directory    str    Relative path from the workingDirectory to the requested directory.

Return:
	returnMsg    str    A string that indicates if the proper directory was found, and a message indicating more specifics.
"""
def getFilesInfo(workingDirectory: str, directory: str = ".") -> str:
	returnMsg: str = ""
	try:
		wdPath: str = os.path.abspath(workingDirectory)
		fullPath: str = os.path.normpath(os.path.join(wdPath, directory))

		if (not (os.path.commonpath([wdPath, fullPath]) == wdPath)):
			returnMsg = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		elif (not (os.path.isdir(fullPath))):
			returnMsg = f'Error: "{directory}" is not a directory'
		else:
			#returnMsg = f'Success: "{directory}" is within the working directory'
			dirName: str = directory

			if (directory == "."):
				dirName = "current"

			contentsList: list[str] = [f"Result for {dirName} directory:",]
			for item in os.listdir(fullPath):
				itemPath: str = os.path.normpath(os.path.join(fullPath, item))
				itemName: str = item
				itemSize: int = os.path.getsize(itemPath)
				itemDirectoryStatus: bool = os.path.isdir(itemPath)

				contentsList.append(f"- {itemName}: file_size={itemSize} bytes, is_dir={itemDirectoryStatus}")

			returnMsg = "\n".join(contentsList)
		
	except Exception as e:
		returnMsg = f"Error: Unknown issue encountered.\n\tMessage: {e}"



	return returnMsg


schema_getFilesInfo = {
	"type": "function",
	"function": {
		"name": "get_files_info",
		"description": "Lists the files and subdirectories inside a specified directory relative to the working directory, additionally providing the file sizes and whether or not the files are directories.",
		"parameters": {
			"type": "object",
			"properties": {
				"directory": {
					"type": "string",
					"description": "The path of the directory to list files from, relative to the working directory (default is the working directory itself).",
				},
			},
		},
	},
}
