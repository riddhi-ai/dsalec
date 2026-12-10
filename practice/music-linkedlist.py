class Node:
    def __init__(self, song):
        self.song = song
        self.next = None

class Playlist:
    def __init__(self):
        self.head = self.tail = None

    def add(self, song):
        new = Node(song)
        if self.head is None:       # First song
            self.head = new
        else:
            self.tail.next = new    # Link the last song to the new one
        self.tail = new

    def display(self):
        current = self.head
        while current:
            print(current.song, end=" -> ")
            current = current.next
        print("End")

p = Playlist()
p.add("Kesariya")
p.add("Delicate")
p.display()