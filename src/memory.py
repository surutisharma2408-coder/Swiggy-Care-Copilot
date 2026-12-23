class ConversationMemory:

    def __init__(self):
        self.history = {}

    def add_message(self, session_id, role, message):
        if session_id not in self.history:
            self.history[session_id] = []

        self.history[session_id].append({
            "role": role,
            "message": message
        })

    def get_history(self, session_id):
        return self.history.get(session_id, [])

    def clear(self, session_id):
        self.history.pop(session_id, None)


memory = ConversationMemory()