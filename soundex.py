def soundex_greek(name):
    name = name.upper().replace("Ά","Α").replace("Έ","Ε").replace("Ή","Η").replace("Ί","Ι").replace("Ό","Ο").replace("Ύ","Υ").replace("Ώ","Ω")
    
    first_letter = name[0]
    
    mapping = {
        "ΒΠΦ": "1",
        "ΓΚΧ": "2",
        "ΔΤΘ": "3",
        "Λ": "4",
        "ΜΝ": "5",
        "Ρ": "6",
        "ΣΖΞΨ": "7"
    }
    
    vowels = "ΑΕΗΙΟΥΩ"
    
    def encode(char):
        if char in vowels:
            return "0"
        for key in mapping:
            if char in key:
                return mapping[key]
        return "0"
    
    encoded = [encode(c) for c in name[1:]]
    
    result = []
    prev = ""
    for num in encoded:
        if num != prev:
            result.append(num)
        prev = num
    
    result = [n for n in result if n != "0"]
    
    code = first_letter + "".join(result)
    
    return (code + "000")[:4]

print(soundex_greek("Γιώργος"))
print(soundex_greek("Μαρία"))
print(soundex_greek("Άννα"))