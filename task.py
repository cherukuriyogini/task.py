queue = []
front = -1
rear = -1

def is_empty():
    return front == -1 and rear == -1

def enqueue(item):
    global front, rear
    queue.append(item)
    if front == -1:   # first element
        front = 0
    rear += 1

def dequeue():
    global front, rear
    if is_empty():
        return -1
    item = queue[front]
    front += 1

    if front > rear:   # queue becomes empty
        front = rear = -1
    return item


# Enqueue items
n = int(input())
arr = list(map(int, input().split()))[:n]
for i in range(n):
    enqueue(arr[i])

# Dequeue items
while not is_empty():
    print(dequeue())
