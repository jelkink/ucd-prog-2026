import datetime as dt

class Log:

    def __init__(self, filename):
        self.filename = filename
        with open(self.filename, 'w') as f:
            f.write("")  # Clear the file
        self.write("Start log")

    def write(self, message):
        date = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full_message = f"[{date}] {message}"
        with open(self.filename, 'a') as f:
            f.write(full_message + '\n')
