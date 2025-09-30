# Implementing a Queue Class
 
class Queue:
    def __init__(self):
        self.queue = []
    
    def enqueue(self,data):
        self.queue.append(data)
    
    def dequeue(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue.pop(0)
    
    def peek(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue[0]
    
    def display(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue

    
    def isEmpty(self):
        return not self.queue
    
    def size(self):
        return len(self.queue)


# Implementing Queue with linked list

class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.length = 0
    
    def enqueue(self,element):
        newnode = Node(element)
        if self.is_empty():
            self.front = self.rear = newnode
        else:
            self.rear.next = newnode
            self.rear = newnode
        self.length += 1
        return

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        else:
            data = self.front.data
            self.front = self.front.next
            if self.front is None:
                self.rear = None
        self.length -= 1
        return data
    
    def peek(self):
        if self.is_empty():
            return "Queue is empty"
        return self.front.data
        
        
    def is_empty(self):
        return self.length == 0

    def size(self):
        return self.length
    
    def display(self):
        if self.is_empty():
            return "Queue is empty"
        current = self.front
        while current:
            print(current.data,end=" -> ")
            current = current.next
        print("None")
    
# impelementating circular Queue

class CircularQueue:
    def __init__(self,capacity):
        self.queue = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = 0
        self.size = 0
    
    def enqueue(self,data):
        if self.size == self.capacity:
            print("Queue is full")
            return
        self.queue[self.rear] = data
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
 
    def dequeue(self):
        if self.size == 0:
            print("Queue is empty")
            return
        data = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return data
    
    def peek(self):
        if self.size == 0:
            print("Queue is empty")
            return
        return self.queue[self.front]
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.capacity
    
    def display(self):
        if self.size == 0:
            print("Queue is empty")
            return
        idx = self.front
        counter = 0
        while counter < self.size:
            print(self.queue[idx],end=" -> ")
            idx = (idx + 1) % self.capacity
            counter += 1
        print("None")



        
    


