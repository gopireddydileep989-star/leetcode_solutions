# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        temp = head
        count = 0
        while temp is not None:
            count += 1
            temp = temp.next
        
        count //= 2
        temp2 = head
        while temp2 is not None:
            if count > 0:
                count -= 1
                temp2 = temp2.next
            else:
                return temp2