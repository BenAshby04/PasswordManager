import json

class Account:
    def __init__(self, username, password, website, url, notes):
        self.username = username
        self.password = password
        self.website_name = website
        self.url = url
        self.notes = notes

    def to_dict(self):
        return self.__dict__.copy()