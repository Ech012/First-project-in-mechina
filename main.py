from filter_text import main_fucntion
from graphing import main_graph
from internet_methods import get_the_text
from filter_text import write_the_words
url = input("Enter a url you want to inspect: ")
pure_text = get_the_text(url)

write_the_words(pure_text)
main_graph()

filter_text = main_fucntion(pure_text, url)