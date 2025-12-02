import re

#Step 1: Create a regex object
phoneNumRegex = re.compile(r'(\d{3})-\d{3}-\d{4}')
mo = phoneNumRegex.search('My number is 415-555-4342.')

#Step 2: Accessing groups
phoneNumRegexGroup = re.compile(r'(\d{3})-\d{3}-\d{4}')
mo2 = phoneNumRegexGroup.search('My number is 415-555-4242.')
areaCode = mo2.group(1)
fullNumber = mo2.group(0)

#Step 3: Using the pipe character for matching multiple patterns
heroRegex = re.compile(r'Batman|Tina Fey')
mo3 = heroRegex.search('Batman and Tina Fey.')
firstHero = mo3.group()
secondHero = heroRegex.search('Tina Fey and Batman.').group()

#Step 4: Optional matching with the question mark
batRegex = re.compile(r'Bat(wo)?man')
mo4 = batRegex.search('The Adventures of Batman.')
mo5 = batRegex.search('The Adventures of Batwoman.')
batman = mo4.group()
batwoman = mo5.group()

#Step 5: Matching zero or more with the star
batStarRegex = re.compile(r'Bat(wo)*man')
mo6 = batStarRegex.search('The Adventures of Batwoman.')
mo7 = batStarRegex.search('The Adventures of Batwowowoman.')
batwomanStar = mo6.group()
batwowowomanStar = mo7.group()

#Step 6: Matching one or more with the plus
batPlusRegex = re.compile(r'Bat(wo)+man')
mo8 = batPlusRegex.search('The Adventures of Batwoman.')
mo9 = batPlusRegex.search('The Adventures of Batwowowoman.')
batwomanPlus = mo8.group()
batwowowomanPlus = mo9.group()

#Step 7: Matching specific repetitions with curly braces
haRegex = re.compile(r'(Ha){3}')
mo10 = haRegex.search('HaHaHa')
haRepetition = mo10.group()

#Step 8: Greedy vs. non-greedy matching
greedyHaRegex = re.compile(r'(Ha){3,5}')
mo11 = greedyHaRegex.search('HaHaHaHaHa')
greedyHa = mo11.group()
nonGreedyHaRegex = re.compile(r'(Ha){3,5}?')
mo12 = nonGreedyHaRegex.search('HaHaHaHaHa')
nonGreedyHa = mo12.group()

#Step 9: The findall() method
phoneNumFindallRegex = re.compile(r'\d{3}-\d{3}-\d{4}')
phoneNumbers = phoneNumFindallRegex.findall('Cell: 415-555-9999 Work: 212-555-0000')
# -> ['415-555-9999', '212-555-0000']

phoneNumFindallRegex = re.compile(r'(\d{3})-(\d{3})-(\d{4})')
phoneNumbersGroups = phoneNumFindallRegex.findall('Cell: 415-555-9999 Work: 212-555-0000')
# -> [('415', '555', '9999'), ('212', '555', '0000')]

#Step 10: Making your own character classes
vowelRegex = re.compile(r'[aeiouAEIOU]')
vowels = vowelRegex.findall('RoboCop eats baby food. BABY FOOD.')
# -> ['o', 'o', 'o', 'e', 'a', 'a', 'o', 'o', 'A', 'O', 'O']

#Step 11: The caret and dollar sign characters
# 1. ^ matches the START of the string
starts_regex = re.compile(r'^Hello')
print(starts_regex.search('Hello World')) # MATCH: String starts with 'Hello'
print(starts_regex.search('Oh, Hello'))   # NONE: String starts with 'Oh'

# 2. $ matches the END of the string
ends_regex = re.compile(r'World$')
print(ends_regex.search('Hello World'))   # MATCH: String ends with 'World'
print(ends_regex.search('World is big'))  # NONE: String ends with 'big'

# 3. ^...$ matches the WHOLE string (Exact match)
exact_regex = re.compile(r'^\d+$')        # Start with digit, end with digit
print(exact_regex.search('12345'))        # MATCH: Entire string is digits
print(exact_regex.search('12345abc'))     # NONE: Has non-digits at the end

#Step 12: The wildcard character
wildcardRegex = re.compile(r'.at')
wildcardMatches = wildcardRegex.findall('The cat in the hat sat on the flat mat.')
# -> ['cat', 'hat', 'sat', 'lat', 'mat']

#Step 13: Matching everything with dot-star
nameRegex = re.compile(r'First Name: (.*) Last Name: (.*)')
mo13 = nameRegex.search('First Name: Al Last Name: Sweigart')
firstName = mo13.group(1)
lastName = mo13.group(2)
# -> firstName = 'Al', lastName = 'Sweigart'

#Step 14: Matching newlines with the dot character
newlineRegex = re.compile(r'.*', re.DOTALL)
mo14 = newlineRegex.search('Serve the public trust.\nProtect the innocent.\nUphold the law.')
dotAllMatch = mo14.group()
# -> 'Serve the public trust.\nProtect the innocent.\nUphold the law

#Step 15: Managing complex regexes with the VERBOSE flag
# Here we create a regex to match email addresses.

# 1. We use triple quotes (''') for multi-line strings.
# 2. We use re.VERBOSE to allow spaces and comments.
# 3. We use re.IGNORECASE to match 'EMAIL', 'Email', 'email'.
# We combine flags using the pipe character (|).

email_regex = re.compile(r'''
    [a-zA-Z0-9._%+-]+      # username (letters, numbers, dots, etc.)
    @                      # the @ symbol
    [a-zA-Z0-9.-]+         # domain name (like "gmail" or "yahoo")
    (\.[a-zA-Z]{2,4})      # top-level domain (like .com, .net, .org)
''', re.VERBOSE | re.IGNORECASE)

text = "Contact us at SUPPORT@MySite.com or info@mysite.net"

matches = email_regex.findall(text)

print("Found emails:")
for email in matches:
    # findall with groups might return tuples, generally for simple regex 
    # without extra groups it returns strings. 
    # In this specific regex, findall returns the groups. 
    # Let's see what it found.
    print(email) 
    # Note: Since I used parentheses around (\.[a-zA-Z]{2,4}), findall might return just the extension.
    # To fix this in real life, we usually put the whole thing in one big group or remove inner groups.