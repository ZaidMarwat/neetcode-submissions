class Node:
    def __init__(self, val=-1, prv=None, nxt=None):
        self.val = val
        self.nxt = nxt
        self.prv = prv

class LinkedList:
    def __init__(self):
        self.dummy = Node()
        self.dummy.nxt = self.dummy.prv = self.dummy

    def get(self, index: int) -> int:
        cur = self.dummy
        for i in range(index + 1):
            cur = cur.nxt
            if cur == self.dummy:
                return -1
        return cur.val

    def insertHead(self, val: int) -> None:
        node = Node(val, self.dummy, self.dummy.nxt)
        self.dummy.nxt.prv = node
        self.dummy.nxt = node

    def insertTail(self, val: int) -> None:
        node = Node(val, self.dummy.prv, self.dummy)
        self.dummy.prv.nxt = node
        self.dummy.prv = node

    def remove(self, index: int) -> bool:
        cur = self.dummy
        for i in range(index + 1):
            cur = cur.nxt
            if cur == self.dummy:
                return False
        cur.prv.nxt, cur.nxt.prv = cur.nxt, cur.prv
        return True

    def getValues(self) -> List[int]:
        ret = []
        cur = self.dummy.nxt
        while cur != self.dummy:
            ret.append(cur.val)
            cur = cur.nxt
        return ret
        
