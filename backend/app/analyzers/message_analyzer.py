message=input("Enter your message")
message = message.lower()
print(message.split())
words=(message.split())

clean_words=[]
for w in words:
    clean_words.append(w.strip("! . , ? ; : @ # _ "))
    print(clean_words)
Account = ["urgent","immediately","now","password","OTP", "blocked"]

found=False

for word in Account:
    if word.lower() in clean_words:
        print(word, "detected")
        found = True
    
if found:
    print("Warning Detected")
else:
    print("No warning detected")