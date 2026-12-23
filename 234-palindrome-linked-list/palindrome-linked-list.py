# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        #traverse for length
        #use table and math to find palindrome mirror
        n = 0
        curr = head
        while curr:
            n += 1
            curr = curr.next

        table = {}
        mid = math.ceil(n / 2)
        count = 0
        
        while head:
            count += 1
            if count > mid:
                mirror = n - count + 1
                if table[mirror] != head.val:
                    return False
            else:
                table[count] = head.val

            head = head.next

        return True

        