
import os

PATH = '/Users/avneeshkumar/Documents/td_client/demo'
dir = os.listdir('/Users/avneeshkumar/Documents/td_client/demo')

for r, d, f in os.walk(PATH):
    for file in f:
        if file.endswith(".txt"):
            print(os.path.join(r, file))


  