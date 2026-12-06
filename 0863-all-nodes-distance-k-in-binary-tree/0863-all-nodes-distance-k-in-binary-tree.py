# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        q=deque()
        def markparent(root, parent_tracker):
           
            q.append(root)
            while q:
                current=q.popleft()
                if current.left:
                    parent_tracker[current.left]=current
                    q.append(current.left)
                if current.right:
                    parent_tracker[current.right]=current
                    q.append(current.right)
        
        parent={}
        visit=set()
        queue=deque()
        markparent(root, parent)
        print(parent)
        queue.append(target)
        visit.add(target)
    
       
        steps=0
        while queue:
            if steps==k:
                break
            
            for _ in range(len(queue)):
                current=queue.popleft()

                if current.left and current.left not in visit:
                    
                    queue.append(current.left)
                    visit.add(current.left)

                if current.right and current.right not in visit:
                    
                    queue.append(current.right)
                    visit.add(current.right)

                if parent.get(current) and parent.get(current) not in visit:
                    queue.append(parent.get(current))
                    visit.add(parent.get(current))
            steps=steps+1
       
        return [nodes.val for nodes in queue]





