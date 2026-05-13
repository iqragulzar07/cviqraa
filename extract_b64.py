
import re

with open('app.py', 'r', encoding='utf-8') as f:
    content = f.read()

match = re.search(r'PROFILE_IMAGE_B64\s*=\s*"([^"]+)"', content)
if match:
    with open('b64_temp.txt', 'w') as f:
        f.write(match.group(1))
    print("Success")
else:
    print("Failed to find image string")
