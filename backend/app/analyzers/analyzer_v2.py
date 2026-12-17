def analyze_message(text):
    text = text.lower()
    words=(text.split())

    clean_words=[]
    for w in words:
        clean_words.append(w.strip("! . , ? ; : @ # _ "))

    urgent_words = ["urgent","immediately","now","password","OTP", "blocked"]
    detected=[]

    for word in urgent_words:
        if word.lower() in clean_words:
            detected.append(word)
    return detected        

message=input("Enter your message:")
result=analyze_message(message)

if result:
    print("Warning Detected.", result)
else:
    print("No Warning Detected")