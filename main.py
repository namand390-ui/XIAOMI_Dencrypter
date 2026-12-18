import pathlib
from modules.withdelete import with_delete
from modules.withoutdelete import without_delete

print(f'{"MIUI_DENCRYPTER".center(100)}\n{"Operations".center(100,"-")}\n{"1. Press 1 For Decrypte without Deleting the original file"}\n{"2. Press 2 for Decrypte with deleting the original file"}\n{"3. Press 3 for Exit"}')
operation = int(input("Enter your Choice for operations: "))

if operation == 1:
    file = str(input("Enter your file path: "))
    filepath = file.strip('"').replace("\\", "/")
    file_extension = pathlib.Path(filepath).suffix.lstrip(".").lower()
    nodelete = without_delete(filepath, file_extension)
    print(nodelete)
elif operation == 2:
    file = str(input("Enter your file path: "))
    filepath = file.strip('"').replace("\\", "/")
    file_extension = pathlib.Path(filepath).suffix.lstrip(".").lower()
    delete_method = with_delete(filepath, file_extension)
    print(delete_method)
elif operation == 3:
    exit()
else:
    print("Invalid Choice")
    exit()