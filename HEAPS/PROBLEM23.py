#MERGE K SORTED LISTS


import heapq


# Definition of a singly linked list node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists):

        # Step 1: Initialize Min Heap
        min_heap = []

        # Step 2: Create dummy node for result
        dummy = ListNode(0)
        current = dummy

        # Step 3: Insert the first node of every non-empty list
        for i in range(len(lists)):
            if lists[i]:
                heapq.heappush(
                    min_heap,
                    (lists[i].val, i, lists[i])
                )

        # Step 4: Process nodes until heap becomes empty
        while min_heap:

            # Extract the smallest node
            value, i, node = heapq.heappop(min_heap)

            # Connect it to the result linked list
            current.next = node
            current = current.next

            # Insert the next node from the same list
            if node.next:
                heapq.heappush(
                    min_heap,
                    (node.next.val, i, node.next)
                )

        # Step 5: Return the merged linked list
        return dummy.next


# Convert a Python list into a linked list
def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Print the linked list
def print_linked_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    print(result)


# -------------------------------
# INPUT
# -------------------------------

lists = [
    create_linked_list([1, 4, 5]),
    create_linked_list([1, 3, 4]),
    create_linked_list([2, 6])
]

# -------------------------------
# EXECUTION
# -------------------------------

solution = Solution()
merged_head = solution.mergeKLists(lists)

# -------------------------------
# OUTPUT
# -------------------------------

print("Merged Linked List:")
print_linked_list(merged_head)
