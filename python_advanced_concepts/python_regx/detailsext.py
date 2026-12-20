import re
text = """Name: RamAge: 21Email: ram@gmail.comPhone: 9841234567"""
y=re.search(r'Name:\s*(.*?)Age:',text)
print("Name:",y.group(1))
z=re.search(r'Age:\s*(\d+)',text)
print("Age:",z.group(1))
# Extract email
email = re.search(r"Email:\s*([\w.]+@[\w.]+\.\w+)", text)

# Extract phone
phone = re.search(r"Phone:\s*(\d{10})", text)
print("Email:", email.group(1))
print("Phone:", phone.group(1))