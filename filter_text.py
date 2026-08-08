from constants import regex_to_use
from constants import STOPWORDS
from constants import SUSPICIOUS_KEYWORDS
from collections import Counter
from img_proc import main_model_function
from internet_methods import get_all_images

# first part

# level one - make the raw text a list

def removing_non_important_words(RAW_TEXT):
    rew_text_list = regex_to_use(RAW_TEXT)

    # removing all the stop words from the list
    rew_text_list = list(filter(lambda a: a not in STOPWORDS, rew_text_list))

    # removing all the words that thier len is below 2
    rew_text_list = list(filter(lambda a: len(a) > 2, rew_text_list))
    return rew_text_list


# a sorted dict with all the words
def count_and_sort_a_text(raw_text_list):
    counter_word_dict = Counter(raw_text_list)
    counter_word_dict = dict(sorted(counter_word_dict.items(), key=lambda item: item[1]))
    return counter_word_dict


def sort_dict_words(counter_word_dict):
    words_from_the_dict_sort_by_size = list(reversed(counter_word_dict.keys()))
    return words_from_the_dict_sort_by_size


# making the list of tuples
def list_tuple_maker(words_from_the_dict_sort_by_size, counter_word_dict):
    list_of_tuples = []

    for i in words_from_the_dict_sort_by_size:
        tuple_of_word = (i, counter_word_dict[i])
        list_of_tuples.append(tuple_of_word)

    list_of_tuples = list_of_tuples[0:40]
    return list_of_tuples


def find_sus_word(list_of_tuples):
    suspicious_words = []
    # finding the suspicous words
    for i in list_of_tuples:
        if i[0] in SUSPICIOUS_KEYWORDS:
            suspicious_words.append(i[0])
    return suspicious_words

def find_sus_word_in_a_list(words):
    suspicious_words = []
    for i in words:
        if i in SUSPICIOUS_KEYWORDS:
            suspicious_words.append(i)
    return suspicious_words

# cheking if the doc is a sus doc
def check_if_sus_doc(suspicious_words):
    if len(suspicious_words) >= 7:
        return True
    return False



def edit_the_log(list_of_tuples, suspicious_words):
    is_sus_document = check_if_sus_doc(suspicious_words)

    with open("log.txt", "r+") as f:
        for i in list_of_tuples:

            if i[0] in suspicious_words:
                text = f"{i[0]} : {i[1]}" + " SUSPICIOUS" + "\n"
                f.write(text)

            else:
                text = f"{i[0]} : {i[1]}" + "\n"
                f.write(text)

        if is_sus_document:
            f.write("Document is classified as suspicious" + "\n")
        else:
            f.write("Document does not appear suspicious" + "\n")


def edit_the_log_with_images(list_of_tuples, suspicious_words, url):
    is_sus_document = check_if_sus_doc(suspicious_words)

    with open("log.txt", "w+") as f:
        f.write(f"Document URL : {url}" + "\n")
        for i in list_of_tuples:

            if i[0] in suspicious_words:
                text = f"{i[0]} : {i[1]}" + " SUSPICIOUS" + "\n"
                f.write(text)

            else:
                text = f"{i[0]} : {i[1]}" + "\n"
                f.write(text)

        if is_sus_document:
            f.write("Document is classified as suspicious" + "\n")
        else:
            f.write("Document does not appear suspicious" + "\n")

        f.write("Images" + "\n")
        f.write("\n")

        list_of_images = get_all_images(url)
        #some of the urls are not valid
        for i in list_of_images:
            try:
                text = "https:" + i
                text_model = main_model_function(text)
                f.write(i + "\n")
                f.write(text_model + "\n")
                f.write("\n")

            except Exception as e:
                pass

        f.write("*"*50 + "\n")



def write_the_words(text_to_work):
    raw_text_list = removing_non_important_words(text_to_work)
    counter_word_dict = count_and_sort_a_text(raw_text_list)
    sorted_dict_words = sort_dict_words(counter_word_dict)
    list_of_tuples = list_tuple_maker(sorted_dict_words, counter_word_dict)
    suspicious_words = find_sus_word(list_of_tuples)
    edit_the_log(list_of_tuples, suspicious_words)


# the main function that does all the opration
def main_fucntion(text_to_work, url):
    raw_text_list = removing_non_important_words(text_to_work)
    counter_word_dict = count_and_sort_a_text(raw_text_list)
    sorted_dict_words = sort_dict_words(counter_word_dict)
    list_of_tuples = list_tuple_maker(sorted_dict_words, counter_word_dict)
    suspicious_words = find_sus_word(list_of_tuples)
    edit_the_log(list_of_tuples, suspicious_words)
    edit_the_log_with_images(list_of_tuples, suspicious_words, url)




