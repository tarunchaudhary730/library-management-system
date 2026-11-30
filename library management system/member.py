class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.issued_books = []

    def display_member(self):
        print("Member ID:", self.member_id)
        print("Member Name:", self.name)
        print("Issued Books:", self.issued_books)