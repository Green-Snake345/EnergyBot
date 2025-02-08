from json import load, dumps
from time import time

start=time()
with open('messages.json', encoding='utf-8') as file:
    data=load(file)
messages: list[dict]=data['messages']
messages.reverse()
temp_msgs={message['id']: message['content'] for message in messages}
answers={}

for message in messages:
    if message['reply_message'] is not None:
        text=temp_msgs.get(message['reply_message'])
        if text is None:
           continue
        if answers.get(text) is not None:
            answers[text].append(message['content'])
            continue
        answers[text]=[message['content']]
with open('answers.json', 'w', encoding='utf-8') as file:
    file.write(dumps({'answers': answers}, ensure_ascii=False))

print(f'Программа выполнена за {round(time() - start, 2)} секунд')
input()
