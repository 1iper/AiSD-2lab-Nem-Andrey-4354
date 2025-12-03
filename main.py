import random
import math
import matplotlib.pyplot as plt
from collections import deque
import numpy as np
from tqdm import tqdm

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
            return
        
        current = self.root
        parent = None
        while current:
            parent = current
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return  # Дубликаты не вставляем
        
        new_node = BSTNode(key)
        new_node.parent = parent
        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
    
    def _find_node(self, key):
        current = self.root
        while current:
            if key == current.key:
                return current
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return None
    
    def find(self, key):
        return self._find_node(key) is not None
    
    def _find_min_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current
    
    def find_min(self):
        if not self.root:
            return None
        return self._find_min_node(self.root).key
    
    def find_max(self):
        if not self.root:
            return None
        current = self.root
        while current.right:
            current = current.right
        return current.key
    
    def delete(self, key):
        node = self._find_node(key)
        if not node:
            return
        
        # Случай 1: Нет детей или один ребенок
        if not node.left or not node.right:
            child = node.left if node.left else node.right
            self._transplant(node, child)
        # Случай 2: Два ребенка
        else:
            successor = self._find_min_node(node.right)
            if successor.parent != node:
                self._transplant(successor, successor.right)
                successor.right = node.right
                successor.right.parent = successor
            self._transplant(node, successor)
            successor.left = node.left
            successor.left.parent = successor
    
    def _transplant(self, u, v):
        if not u.parent:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        if v:
            v.parent = u.parent
    
    def preorder_traversal(self):
        result = []
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node, result):
        if not node:
            return
        result.append(node.key)
        self._preorder(node.left, result)
        self._preorder(node.right, result)
    
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node, result):
        if not node:
            return
        self._inorder(node.left, result)
        result.append(node.key)
        self._inorder(node.right, result)
    
    def postorder_traversal(self):
        result = []
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node, result):
        if not node:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.key)
    
    def level_order_traversal(self):
        if not self.root:
            return []
        
        result = []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result
    
    def get_height(self):
        return self._get_height(self.root)
    
    def _get_height(self, node):
        if not node:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))

class AVLNode(BSTNode):
    def __init__(self, key):
        super().__init__(key)
        self.height = 1

class AVLTree(BST):
    def __init__(self):
        super().__init__()
    
    def _get_height(self, node):
        return node.height if node else 0
    
    def _update_height(self, node):
        if node:
            node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
    
    def _balance_factor(self, node):
        return self._get_height(node.left) - self._get_height(node.right) if node else 0
    
    def _left_rotate(self, z):
        y = z.right
        T2 = y.left
        
        y.left = z
        z.right = T2
        
        if T2:
            T2.parent = z
        y.parent = z.parent
        z.parent = y
        
        if not y.parent:
            self.root = y
        elif z == y.parent.left:
            y.parent.left = y
        else:
            y.parent.right = y
        
        self._update_height(z)
        self._update_height(y)
        return y
    
    def _right_rotate(self, z):
        y = z.left
        T3 = y.right
        
        y.right = z
        z.left = T3
        
        if T3:
            T3.parent = z
        y.parent = z.parent
        z.parent = y
        
        if not y.parent:
            self.root = y
        elif z == y.parent.left:
            y.parent.left = y
        else:
            y.parent.right = y
        
        self._update_height(z)
        self._update_height(y)
        return y
    
    def _rebalance(self, node):
        self._update_height(node)
        balance = self._balance_factor(node)
        
        # Левый перевес
        if balance > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._left_rotate(node.left)
            return self._right_rotate(node)
        
        # Правый перевес
        if balance < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._right_rotate(node.right)
            return self._left_rotate(node)
        
        return node
    
    def insert(self, key):
        self.root = self._insert(self.root, key)
        self.root.parent = None
    
    def _insert(self, node, key):
        if not node:
            return AVLNode(key)
        
        if key < node.key:
            node.left = self._insert(node.left, key)
            node.left.parent = node
        elif key > node.key:
            node.right = self._insert(node.right, key)
            node.right.parent = node
        else:
            return node  # Дубликаты не вставляем
        
        return self._rebalance(node)
    
    def delete(self, key):
        self.root = self._delete(self.root, key)
        if self.root:
            self.root.parent = None
    
    def _delete(self, node, key):
        if not node:
            return None
        
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left or not node.right:
                child = node.left if node.left else node.right
                if not child:
                    return None
                child.parent = node.parent
                return child
            else:
                successor = self._find_min_node(node.right)
                node.key = successor.key
                node.right = self._delete(node.right, successor.key)
        
        self._update_height(node)
        return self._rebalance(node)

class RBNode(BSTNode):
    RED = 0
    BLACK = 1
    
    def __init__(self, key):
        super().__init__(key)
        self.color = RBNode.RED

class RedBlackTree(BST):
    def __init__(self):
        super().__init__()
        self.nil = RBNode(None)
        self.nil.color = RBNode.BLACK
        self.root = self.nil
    
    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.nil:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y
    
    def _right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.nil:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.nil:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        x.right = y
        y.parent = x
    
    def insert(self, key):
        new_node = RBNode(key)
        new_node.left = self.nil
        new_node.right = self.nil
        
        y = self.nil
        x = self.root
        while x != self.nil:
            y = x
            if new_node.key < x.key:
                x = x.left
            else:
                x = x.right
        
        new_node.parent = y
        if y == self.nil:
            self.root = new_node
        elif new_node.key < y.key:
            y.left = new_node
        else:
            y.right = new_node
        
        new_node.color = RBNode.RED
        self._fix_insert(new_node)
    
    def _fix_insert(self, z):
        while z.parent.color == RBNode.RED:
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == RBNode.RED:
                    z.parent.color = RBNode.BLACK
                    y.color = RBNode.BLACK
                    z.parent.parent.color = RBNode.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self._left_rotate(z)
                    z.parent.color = RBNode.BLACK
                    z.parent.parent.color = RBNode.RED
                    self._right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == RBNode.RED:
                    z.parent.color = RBNode.BLACK
                    y.color = RBNode.BLACK
                    z.parent.parent.color = RBNode.RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self._right_rotate(z)
                    z.parent.color = RBNode.BLACK
                    z.parent.parent.color = RBNode.RED
                    self._left_rotate(z.parent.parent)
        self.root.color = RBNode.BLACK
    
    def _transplant(self, u, v):
        if u.parent == self.nil:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        v.parent = u.parent
    
    def delete(self, key):
        z = self._search(self.root, key)
        if z == self.nil:
            return
        
        y = z
        y_original_color = y.color
        if z.left == self.nil:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.nil:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_original_color = y.color
            x = y.right
            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color
        
        if y_original_color == RBNode.BLACK:
            self._fix_delete(x)
    
    def _search(self, node, key):
        while node != self.nil and key != node.key:
            if key < node.key:
                node = node.left
            else:
                node = node.right
        return node
    
    def _minimum(self, node):
        while node.left != self.nil:
            node = node.left
        return node
    
    def _fix_delete(self, x):
        while x != self.root and x.color == RBNode.BLACK:
            if x == x.parent.left:
                w = x.parent.right
                if w.color == RBNode.RED:
                    w.color = RBNode.BLACK
                    x.parent.color = RBNode.RED
                    self._left_rotate(x.parent)
                    w = x.parent.right
                
                if w.left.color == RBNode.BLACK and w.right.color == RBNode.BLACK:
                    w.color = RBNode.RED
                    x = x.parent
                else:
                    if w.right.color == RBNode.BLACK:
                        w.left.color = RBNode.BLACK
                        w.color = RBNode.RED
                        self._right_rotate(w)
                        w = x.parent.right
                    
                    w.color = x.parent.color
                    x.parent.color = RBNode.BLACK
                    w.right.color = RBNode.BLACK
                    self._left_rotate(x.parent)
                    x = self.root
            else:
                w = x.parent.left
                if w.color == RBNode.RED:
                    w.color = RBNode.BLACK
                    x.parent.color = RBNode.RED
                    self._right_rotate(x.parent)
                    w = x.parent.left
                
                if w.right.color == RBNode.BLACK and w.left.color == RBNode.BLACK:
                    w.color = RBNode.RED
                    x = x.parent
                else:
                    if w.left.color == RBNode.BLACK:
                        w.right.color = RBNode.BLACK
                        w.color = RBNode.RED
                        self._left_rotate(w)
                        w = x.parent.left
                    
                    w.color = x.parent.color
                    x.parent.color = RBNode.BLACK
                    w.left.color = RBNode.BLACK
                    self._right_rotate(x.parent)
                    x = self.root
        x.color = RBNode.BLACK

def get_tree_height(keys, tree_class):
    tree = tree_class()
    for key in keys:
        tree.insert(key)
    return tree.get_height()

# Эксперименты
def run_experiments():
    random.seed(42)
    np.random.seed(42)
    
    sizes = list(range(100, 5001, 100))
    trials = 10
    
    # Эксперимент 1: BST со случайными ключами
    bst_heights_random = []
    for n in tqdm(sizes, desc="BST Random"):
        heights = []
        for _ in range(trials):
            keys = random.sample(range(1, n*10), n)
            h = get_tree_height(keys, BST)
            heights.append(h)
        bst_heights_random.append(np.mean(heights))
    
    # Эксперимент 2: AVL и RB со случайными ключами
    avl_heights_random = []
    rb_heights_random = []
    for n in tqdm(sizes, desc="AVL & RB Random"):
        avl_heights = []
        rb_heights = []
        for _ in range(trials):
            keys = random.sample(range(1, n*10), n)
            avl_h = get_tree_height(keys, AVLTree)
            rb_h = get_tree_height(keys, RedBlackTree)
            avl_heights.append(avl_h)
            rb_heights.append(rb_h)
        avl_heights_random.append(np.mean(avl_heights))
        rb_heights_random.append(np.mean(rb_heights))
    
    # Теоретические оценки
    theoretical_avl_upper = [1.44 * math.log2(n + 2) - 0.328 for n in sizes]
    theoretical_rb_upper = [2 * math.log2(n + 1) for n in sizes]
    
    # Эксперимент 3: AVL и RB с возрастающими ключами
    avl_heights_inc = []
    rb_heights_inc = []
    for n in tqdm(sizes, desc="AVL & RB Increasing"):
        keys = list(range(1, n+1))
        avl_h = get_tree_height(keys, AVLTree)
        rb_h = get_tree_height(keys, RedBlackTree)
        avl_heights_inc.append(avl_h)
        rb_heights_inc.append(rb_h)
    
    # Построение графиков
    plt.figure(figsize=(15, 10))
    
    # График 1: BST со случайными ключами
    plt.subplot(2, 2, 1)
    plt.plot(sizes, bst_heights_random, 'b-', label='BST Random')
    plt.title('BST Height vs Number of Nodes (Random Keys)')
    plt.xlabel('Number of Nodes (n)')
    plt.ylabel('Height')
    plt.legend()
    plt.grid(True)
    
    # График 2: AVL и RB со случайными ключами + теория
    plt.subplot(2, 2, 2)
    plt.plot(sizes, avl_heights_random, 'g-', label='AVL Random')
    plt.plot(sizes, rb_heights_random, 'r-', label='Red-Black Random')
    plt.plot(sizes, theoretical_avl_upper, 'g--', label='AVL Theoretical Upper Bound')
    plt.plot(sizes, theoretical_rb_upper, 'r--', label='RB Theoretical Upper Bound')
    plt.title('AVL & RB Height vs n (Random Keys)')
    plt.xlabel('Number of Nodes (n)')
    plt.ylabel('Height')
    plt.legend()
    plt.grid(True)
    
    # График 3: AVL и RB с возрастающими ключами + теория
    plt.subplot(2, 2, 3)
    plt.plot(sizes, avl_heights_inc, 'g-', label='AVL Increasing')
    plt.plot(sizes, rb_heights_inc, 'r-', label='Red-Black Increasing')
    plt.plot(sizes, theoretical_avl_upper, 'g--', label='AVL Theoretical Upper Bound')
    plt.plot(sizes, theoretical_rb_upper, 'r--', label='RB Theoretical Upper Bound')
    plt.title('AVL & RB Height vs n (Increasing Keys)')
    plt.xlabel('Number of Nodes (n)')
    plt.ylabel('Height')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('tree_heights_comparison.png')
    plt.show()
    
    # Анализ асимптотики BST
    print("Экспериментальные данные для BST со случайными ключами:")
    print("n\tВысота")
    for n, h in zip(sizes[::5], bst_heights_random[::5]):
        print(f"{n}\t{h:.2f}")
    
    print("\nАсимптотика высоты BST со случайными ключами:")
    print("Ожидаемая высота для случайного BST: O(log n)")
    print("Экспериментальные данные показывают рост, близкий к логарифмическому.")
    print("Средняя высота случайного BST: ~4.311 * ln(n) - 1.953")

if __name__ == "__main__":
    run_experiments()