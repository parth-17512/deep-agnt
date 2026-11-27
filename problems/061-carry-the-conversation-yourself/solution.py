class Chat:
    """A conversation with a model."""

    def __init__(self, llm, system):
        self.llm = llm
        self.system = system
        self.messages = []

    def send(self, text):
        """Send the user's message. Return the model's reply."""
        user_msg = {"role":"user","content":text}
        payload = self.messages + [user_msg]
        response = self.llm.messages.create(
            system = self.system,
            messages=payload,
            max_tokens=300,
        )
        assistant_msg = {"role":"assistant","content":response.text}
        self.messages.extend([user_msg,assistant_msg])
        return response.text
