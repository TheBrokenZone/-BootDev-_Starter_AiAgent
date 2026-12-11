from functions.getFilesInfo import schema_getFilesInfo
from functions.getFileContent import schema_getFileContent
from functions.runPythonFile import schema_runPythonFile
from functions.writeFile import schema_writeFile

availableFunctions = [
	schema_getFilesInfo,
	schema_getFileContent,
	schema_runPythonFile,
	schema_writeFile,
]
