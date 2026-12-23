
class Node:
    def __init__(self, n, p):
        self.name = n
        self.parent = p
        self.child_list = []

    def __repr__(self):
        return self.name

    def add_Child(self, name):
        child = Node(name, self)
        self.child_list.append(child)
        return child


class Queue:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def __repr__(self):
        return str(self.items)

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.pop(0)


class Tree:
    def __init__(self, root_name):
        self.root = Node(root_name, None)

    def bfs(self, search_str):
        queue = Queue()
        queue.enqueue(self.root)

        while (len(queue) > 0):
            c_node = queue.dequeue()

            if c_node.name == search_str:
                return c_node

            for child in c_node.child_list:
                queue.enqueue(child)

        return None

    def get_path(self, node):
        path = []

        while node is not None:
            path.append(node.name)
            node = node.parent

        return path[::-1]


# Level 0
tree = Tree("Amit")
Amit = tree.root

# Level 1
Rahul = Amit.add_Child("Rahul")
Priya = Amit.add_Child("Priya")

# Level 2
Nisha = Priya.add_Child("Nisha")
Claire = Priya.add_Child("Claire")
Sanjay = Rahul.add_Child("Sanjay")
Ravi = Rahul.add_Child("Ravi")

# Level 3
Deepak = Sanjay.add_Child("Deepak")
Raj = Sanjay.add_Child("Raj")
Suresh = Sanjay.add_Child("Suresh")
Lisa = Nisha.add_Child("Lisa")
Eric = Claire.add_Child("Eric")

# Level 4
Vinay = Deepak.add_Child("Vinay")
Akash = Deepak.add_Child("Akash")
Gaurav = Raj.add_Child("Gaurav")
Meena = Suresh.add_Child("Meena")
Sam = Lisa.add_Child("Sam")
John = Lisa.add_Child("John")

# Level 5
Ankit = Vinay.add_Child("Ankit")
Harsh = Vinay.add_Child("Harsh")
Aditya = Gaurav.add_Child("Aditya")
Sneha = Gaurav.add_Child("Sneha")
Alice = Gaurav.add_Child("Alice")

Reena = Meena.add_Child("Reena")

# Level 6
Abhishek = Ankit.add_Child("Abhishek")
Puneet = Harsh.add_Child("Puneet")
Vikas = Harsh.add_Child("Vikas")
Varun = Harsh.add_Child("Varun")
Anjali = Sneha.add_Child("Anjali")
Arjun = Sneha.add_Child("Arjun")
Carol = Alice.add_Child("Carol")
Dave = Alice.add_Child("Dave")

# Level 7
Rohan = Abhishek.add_Child("Rohan")
Ajay = Abhishek.add_Child("Ajay")
Nidhi = Anjali.add_Child("Nidhi")
Sachin = Arjun.add_Child("Sachin")
Sumit = Arjun.add_Child("Sumit")

# Level 8
Aruna = Rohan.add_Child("Aruna")
Ramji = Rohan.add_Child("Ramji")
Virat = Ajay.add_Child("Virat")
Isha = Ajay.add_Child("Isha")
Prem = Nidhi.add_Child("Prem")
Lina = Nidhi.add_Child("Lina")


search_str = input("Enter Search String: ").strip().title()

result = tree.bfs(search_str)

print("Search String =", search_str)

if result is not None:
    path = tree.get_path(result)
    print("Path:", "->".join(path))
    print("Path Cost=" + str(len(path) - 1))
else:
    print(search_str, "not found in tree")

print("Eno: 24012011123")
