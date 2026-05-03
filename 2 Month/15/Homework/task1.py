user_words_list = []
similar_words = []

first_user_input = str(input("Enter 2 sentences: \n"))
first_user_input = first_user_input.split()
user_words_list.extend(first_user_input)

second_user_input = str(input())
second_user_input = second_user_input.split()
user_words_list.extend(second_user_input)

for word in first_user_input:
    if word in second_user_input and word not in similar_words:
        similar_words.append(word)

if similar_words:
    result = ", ".join(similar_words)
    print(f'Similar words are: "{result}"')
else:
    print("Similar words - not found.")

