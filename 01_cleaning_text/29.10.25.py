# Removing HTML Tags using Beautiful Soup

from bs4 import BeautifulSoup
str = "<h1>Digital Edify </h1> - India's #1 Premium Training Institute"
cleaned_text = BeautifulSoup(str, 'html.parser').get_text()
print(cleaned_text)



from bs4 import BeautifulSoup
str = "<h1>Digital Edify</h1><p> - India’s <strong>#1</strong> Premium Training Institute</p>"
cleaned_text = BeautifulSoup(str, 'html.parser').get_text()
print(cleaned_text)


# remove urls

import re
str = "Check out the trailer at https.//youtube.com/GAD89D"
str2 = "Read the complete article at https://medium.com/@techworld/ai-future-2025"
str3 = "Get more updates on https://linkedin.com/company/digitaledify"

cleaned_text = re.sub(r'http\S+|wwwS+', '', str2 + " " + str3)

print(cleaned_text)

