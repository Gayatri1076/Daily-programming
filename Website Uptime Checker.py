import urllib.request
import urllib.error

website = input("Enter website URL: ")

if not website.startswith(("http://", "https://")):
    website = "https://" + website

try:
    response = urllib.request.urlopen(website, timeout=5)

    print("Website is ONLINE!")
    print("Status Code:", response.status)

except urllib.error.URLError:
    print("Website is OFFLINE or unreachable!")

except Exception as error:
    print("Error:", error)