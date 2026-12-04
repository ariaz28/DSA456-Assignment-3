class LinearProbingTable:
    student_name = "Arfa Riaz"
    student_number = "111448247"

    class Record:
        def __init__(self, key, value):
            self.key = key
            self.value = value

    def __init__(self, capacity=32):
        self.cap = capacity
        self.the_table = [None] * capacity
        self.size = 0
        self.deleted = self.Record(None, None)

    def find(self, key):
        index = hash(key) % self.cap
        for i in range(self.cap):
            record = self.the_table[index]
            if record is None:
                return -1
            if record is not self.deleted and record.key == key:
                return index
            index = (index + 1) % self.cap
        return -1

    def place(self, record):
        index = hash(record.key) % self.cap
        while self.the_table[index] is not None and self.the_table[index] is not self.deleted:
            index = (index + 1) % self.cap
        self.the_table[index] = record

    def grow(self):
        old_table = self.the_table
        self.cap *= 2
        self.the_table = [None] * self.cap
        for record in old_table:
            if record is not None and record is not self.deleted:
                self.place(record)

    def insert(self, key, value):
        if self.find(key) != -1:
            return False
        if (self.size + 1) / self.cap > 0.7:
            self.grow()
        self.place(self.Record(key, value))
        self.size += 1
        return True

    def modify(self, key, value):
        index = self.find(key)
        if index == -1:
            return False
        self.the_table[index].value = value
        return True

    def remove(self, key):
        index = self.find(key)
        if index == -1:
            return False
        self.the_table[index] = self.deleted
        self.size -= 1
        return True

    def search(self, key):
        index = self.find(key)
        if index == -1:
            return None
        return self.the_table[index].value

    def capacity(self):
        return self.cap

    def __len__(self):
        return self.size
