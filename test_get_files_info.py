from functions.getFilesInfo import getFilesInfo

print(getFilesInfo("calculator", "."))
print(getFilesInfo("calculator", "pkg"))
print(getFilesInfo("calculator", "/bin"))
print(getFilesInfo("calculator", "../"))
