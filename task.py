import heapq

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    # Виведення дерева в консоль
    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret

# Повертає висоту вузла   
def get_height(node):
    if not node:
        return 0
    return node.height

# Різниця між висотами лівого і правого
def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)

# Лівий поворот для балансування
def left_rotate(z):
    y = z.right
    T2 = y.left

    y.left = z
    z.right = T2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y

# Правий поворот для балансування
def right_rotate(y):
    x = y.left
    T3 = x.right

    x.right = y
    y.left = T3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x

# Знаходить вузол з найменш. значенням в піддереві
def min_value_node(node):
    current = node

    while current.left is not None:
        current = current.left

    return current

# Додає новий елемнт у AVL дерево
def insert(root, key):
    if not root:
        return AVLNode(key)
    
    # Вставляємо елемент як у звичайне бінарне дерево пошуку
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root
    
    # Оновлюємо висоту поточного вузла
    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # Перевіряємо баланс
    balance = get_balance(root)

    # Якщо стало незбалансованим, виконуємо повороти
    if balance > 1:
        if key < root.left.key:
            return right_rotate(root)
        else:
            root.left = left_rotate(root.left)
            return right_rotate(root)
        
    if balance < -1:
        if key > root.right.key:
            return left_rotate(root)
        else:
            root.right = right_rotate(root.right)
            return left_rotate(root)
        
    return root

# Видаляє елемент з AVL дерева    
def delete_node(root, key):
    if not root:
        return root
    
    # Шукаємо потрібний елемент
    if key < root.key:
        root.left = delete_node(root.left, key)
    elif key > root.key:
        root.right = delete_node(root.right, key)
    else:
        # Випадок коли у вузла немає одного з піддерев
        if root.left is None:
            temp = root.right
            root = None
            return temp
        elif root.right is None:
            temp = root.left
            root = None
            return temp
        # Якщо є два, беремо мін вузол з правого піддерева
        temp = min_value_node(root.right)
        root.key = temp.key
        root.right = delete_node(root.right, temp.key)

    if root is None:
        return root
    
    # Оновлюємо висоту після видалення
    root.height = 1 + max(get_height(root.left), get_height(root.right))

    # Перевірка балансу
    balance = get_balance(root)

    if balance > 1:
        if get_balance(root.left) >= 0:
            return right_rotate(root)
        else:
            root.left = left_rotate(root.left)
            return right_rotate(root)
        
    if balance < -1:
        if get_balance(root.right) <= 0:
            return left_rotate(root)
        else:
            root.right = right_rotate(root.right)
            return left_rotate(root)
        
    return root

# Завдання_1 Найменше значення в дереві
def find_min_value(root):
    if root is None:
        return None
    
    current = root
    
    # Найменше крайній лівий вузол
    while current.left is not None:
        current = current.left

    return current.key


# Завдання_2 Сума всіх значень в дереві
def sum_tree(root):
    if root is None:
        return 0
    
    #Додаємо значення поточного вузла, лів і прав піддерева.
    return root.key + sum_tree(root.left) + sum_tree(root.right)

# Завдання 3 Мінімальні витрати на обєднання кабелів
def min_connection_cost(cables):
    import heapq

    if not cables:
        return 0
    #Перевтворюємо список в мін купу
    heapq.heapify(cables)
    total_cost = 0

    # Поки залишається більше 1, беремо 2 найкротші і обєднуємо
    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        connection_cost = first + second
        total_cost += connection_cost

        #Новий обєднаний повертаємо у купу
        heapq.heappush(cables, connection_cost)

    return total_cost

# Перевірка
root = None
keys = [10, 20, 30, 25, 28, 27, -1]

# Формуємо дерево з набору значень
for key in keys:
    root = insert(root, key)

print("AVL дерево:")
print(root)

print("Найменше значення в дереві:", find_min_value(root))
print("Сума всіх значень у дереві:", sum_tree(root))

cables = [4, 3, 2, 6]
print("Мінімальні витрати на обєднання кабелів:", min_connection_cost(cables))