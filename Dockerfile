FROM python:3.11.9

WORKDIR /bot

COPY requirements.txt /bot/

RUN pip install --no-cache-dir -r requirements.txt

COPY . /bot

CMD ["python", "main.py", "bot.py"]
