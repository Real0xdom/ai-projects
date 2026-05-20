# 7. Write a python function to remove a given word from a list and strip it at the same time.

story = ["A","B","C","D","E","F"]

def remove_word_from_list(word, list):
    stripped_word = word.strip(" ")

    if stripped_word in list:
        list.remove(stripped_word)
    else:
        print(f"The word {word} is not in the list")
    return list

word = input(f"Please enter the word to remove from this list {story}: ")
updated_story = remove_word_from_list(word, story)
print(updated_story)