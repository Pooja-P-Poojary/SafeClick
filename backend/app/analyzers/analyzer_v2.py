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

def find_links(text):
    link_clues = ["www", ".com", ".in", ".edu", ".net","https", "http", "ftp"]
    text = text.lower()
    words=(text.split())

    links=[]

    for word in words:
        for clues in link_clues:
            if clues in word:
                links.append(word)
                break
    return links

if __name__=="__main__":
    message=input("Enter your message:")
    result=analyze_message(message)
    links = find_links(message)

    if result:
        print("Warning Detected.", result)
    else:
        print("No Warning Detected")

    if links:
        print("Links Found",links)
    else:
        print("Not found")
    
    