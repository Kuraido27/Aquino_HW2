def get_char_frequency(word):
    """Returns a dictionary with character frequencies of the given word"""
    freq = {}
    for char in word:
        if char != " ": 
            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1
    return freq

input_str = input("Enter string: ")

words = [w.strip() for w in input_str.split(",")]

for word in words:
    freq_dict = get_char_frequency(word)
    
    freq_output = ", ".join([f"{char}={count}" for char, count in freq_dict.items()])
    print(freq_output)
