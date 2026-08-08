import matplotlib.pyplot as plot
from matplotlib import pyplot as plt

from filter_text import find_sus_word_in_a_list

def getting_word_list():
    word_dict = {}

    with open("log.txt", "r+") as f:
        text_file = f.readlines()
        for i in text_file:
            if i != text_file[-1]:

                text_list_word = i.split()
                word = text_list_word[0]
                number = text_list_word[2]
                word_dict[word] = int(number)

        return word_dict



def creating_the_graph(word_dict):
    words = list(word_dict.keys())
    numbers = list(word_dict.values())
    suspicious_words = find_sus_word_in_a_list(words)
    print(suspicious_words)
    colors = []
    print(colors)
    for i in words:
        if i in suspicious_words:
            colors.append('red')
        else:
            colors.append('grey')

    plot.figure(figsize = (10,6))
    plot.bar(words, numbers, color = colors)
    plot.title("Top 40 words (red are sus)")
    plot.xlabel("Words")
    plot.ylabel("Numbers")
    plot.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plot.show()



def main_graph():
    word_dict = getting_word_list()
    creating_the_graph(word_dict)

