class HashTable:

    # You cannot change the function prototypes below.  Other than that
	# how you implement the class is your choice as long as it is a hash table


    def __init__(self, cap=32):
        self.capacity_value = cap
        self.table = [None] * self.capacity_value
        self.size = 0

    def insert(self, key, value):
        if self.size / self.capacity_value > 0.7:
            old_table = self.table
            self.capacity_value *= 2
            self.table = [None] * self.capacity_value
            self.size = 0

            # Rehash all existing items
            for item in old_table:
                if item is not None:
                    idx = hash(item[0]) % self.capacity_value
                    while self.table[idx] is not None:
                        idx = (idx + 1) % self.capacity_value
                    self.table[idx] = item
                    self.size += 1

        # Find the position to insert the new key
        idx = hash(key) % self.capacity_value
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                return False  
            idx = (idx + 1) % self.capacity_value
        self.table[idx] = (key, value)
        self.size += 1
        return True

    def modify(self, key, value):
        idx = hash(key) % self.capacity_value
        start_idx = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                self.table[idx] = (key, value)
                return True

            idx = (idx + 1) % self.capacity_value
           # if idx == start_idx:tester
               # break
        return False

    def remove(self, key):
      idx = hash(key) % self.capacity_value
      start_idx = idx
      while self.table[idx] is not None:
            if self.table[idx][0] == key:
                self.table[idx] = None
                self.size -= 1

                # Rehashing the elements
                next_idx = (idx + 1) % self.capacity_value
                while self.table[next_idx] is not None:
                    rehash_key, rehash_value = self.table[next_idx]
                    self.table[next_idx] = None
                    self.size -= 1
                    self.insert(rehash_key, rehash_value)
                    next_idx = (next_idx + 1) % self.capacity_value

                return True
            idx = (idx + 1) % self.capacity_value
            if idx == start_idx:
                break
      return False


    def search(self, key):
        idx = hash(key) % self.capacity_value
        start_idx = idx
        while self.table[idx] is not None:
            if self.table[idx][0] == key:
                return self.table[idx][1]

            idx = (idx + 1) % self.capacity_value
            #if idx == start_idx: tester
                #break
        return None

    def capacity(self):
        return self.capacity_value

    def __len__(self):
        return self.size