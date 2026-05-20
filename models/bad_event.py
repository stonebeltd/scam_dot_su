class BadEvent:
    def __init__(self, event_type: str, text: str):
        self.event_type = event_type   # "antivirus" или "boss"
        self.text = text
