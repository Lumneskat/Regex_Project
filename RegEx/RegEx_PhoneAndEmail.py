import pyperclip, re

# 1. Phone Number Regex
phoneRegex = re.compile(r'''(
    (\d{3}|\(\d{3}\))?                # area code (region code)
    (\s|-|\.)?                        # separator (divider)
    (\d{3})                           # first 3 digits (first 3 numbers)
    (\s|-|\.)                         # separator
    (\d{4})                           # last 4 digits (last 4 numbers)
    (\s*(ext|x|ext.)\s*(\d{2,5}))?    # extension
    )''', re.VERBOSE)

# 2. Email Regex
emailRegex = re.compile(r'''(
    [a-zA-Z0-9._%+-]+      # username
    @                      # @ symbol
    [a-zA-Z0-9.-]+         # domain name
    (\.[a-zA-Z]{2,})      # dot-something
    )''', re.VERBOSE)

# 3. Get text from clipboard
text = str(pyperclip.paste())

matches = []

# Phone number search
for groups in phoneRegex.findall(text):
    
    phoneNum = '-'.join([groups[1], groups[3], groups[5]])
    
    # If there is an extension, add it to the phone number
    if groups[8] != '':
        phoneNum += ' x' + groups[8]
    
    matches.append(phoneNum)

# Email address search
for groups in emailRegex.findall(text):
    
    matches.append(groups[0])

# 4. Copy results to clipboard
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Copied to clipboard:')
    print('\n'.join(matches))
else:
    print('No phone numbers or email addresses found.')