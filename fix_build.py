import os

path = 'SexyAppFramework/source/SexyAppFramework/EditWidget.cpp'

try:
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        lines = f.readlines()
except UnicodeDecodeError:
    with open(path, 'r', encoding='latin-1') as f:
        lines = f.readlines()

new_lines = []
for line in lines:
    if "unsigned int" in line and "theChar" in line and "L'" in line:
        new_lines.append("// " + line)
    else:
        new_lines.append(line)

with open(path, 'w', encoding='utf-8-sig') as f:
    f.writelines(new_lines)

print("Fixed EditWidget.cpp")
