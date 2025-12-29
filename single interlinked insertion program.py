class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def iterate(head):
    temp = head
    while temp is not None:
        print(temp.val, end=" ")
        temp = temp.next


def insert(idx, newnode, head):
    if idx == 0:
        newnode.next = head
        return newnode

    temp = head
    cnt = 0

    while temp is not None and cnt < idx - 1:
        temp = temp.next
        cnt += 1

    if temp is None:
        return head 

    newnode.next = temp.next
    temp.next = newnode
    return head


head = Node(5)
head.next = Node(10)
head.next.next = Node(4)

head = insert(1, Node(7), head) 

iterate(head)
