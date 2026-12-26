def word_frequency(sentence):
    list_sen = sentence.lower().split()
    frequency = {}
    for word in list_sen:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1
    return frequency
    
print(word_frequency("Python is easy and Python is powerful"))
