"""
Python Dictionary Methods with Examples
"""

# ============================================
# CREATING DICTIONARIES
# ============================================

# Empty dict
d = {}

# With items
d = {'name': 'Alice', 'age': 30}
print("Created dict:", d)

# ============================================
# ADDING/UPDATING ITEMS
# ============================================

d = {'a': 1}
d['b'] = 2           # Add/update single item
print("After d['b'] = 2:", d)

d.update({'c': 3})  # Add/update multiple items
print("After update:", d)

# ============================================
# ACCESSING ITEMS
# ============================================

d = {'name': 'Alice', 'age': 30}

print("d['name']:", d['name'])           # 'Alice' (raises KeyError if missing)
print("d.get('name'):", d.get('name'))   # 'Alice'
print("d.get('city', 'NYC'):", d.get('city', 'NYC'))  # 'NYC' (default if missing)

# ============================================
# REMOVING ITEMS
# ============================================

d = {'a': 1, 'b': 2, 'c': 3}

popped = d.pop('b')
print(f"pop('b') returned: {popped}, dict now: {d}")

d = {'a': 1, 'b': 2, 'c': 3}
popped_item = d.popitem()
print(f"popitem() returned: {popped_item}, dict now: {d}")

d = {'a': 1, 'b': 2, 'c': 3}
del d['a']
print("After del d['a']:", d)

d = {'a': 1, 'b': 2}
d.clear()
print("After clear():", d)

# ============================================
# DICTIONARY INFORMATION
# ============================================

d = {'a': 1, 'b': 2}

print("len(d):", len(d))                 # 2 - number of items
print("d.keys():", list(d.keys()))       # ['a', 'b']
print("d.values():", list(d.values()))   # [1, 2]
print("d.items():", list(d.items()))     # [('a', 1), ('b', 2)]

# ============================================
# CHECKING
# ============================================

d = {'a': 1, 'b': 2}

print("'a' in d:", 'a' in d)             # True
print("1 in d.values():", 1 in d.values())  # True

# ============================================
# COPYING
# ============================================

d = {'a': 1}
d2 = d.copy()                            # Shallow copy
print("Copied dict:", d2)

# ============================================
# SETDEFAULT
# ============================================

d = {'a': 1}
result = d.setdefault('b', 2)           # Returns 2, sets d['b'] = 2
print(f"setdefault('b', 2) returned: {result}, dict now: {d}")

# ============================================
# FROMKEYS
# ============================================

keys = ['a', 'b', 'c']
d = dict.fromkeys(keys, 0)               # {'a': 0, 'b': 0, 'c': 0}
print("fromkeys result:", d)
