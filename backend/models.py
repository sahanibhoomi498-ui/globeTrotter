class User:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email


class Trip:
    def __init__(self, id, user_id, name, start_date, end_date, description):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.start_date = start_date
        self.end_date = end_date
        self.description = description