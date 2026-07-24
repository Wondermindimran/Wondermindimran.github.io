import base64
with open(r'C:\Users\USER\Desktop\profilepic.png', 'rb') as f:
    data = base64.b64encode(f.read()).decode()
print(data)