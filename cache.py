from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity         
        self.cache = OrderedDict()       

    def access(self, address):
        if address in self.cache:
            # Hit: move to the end (most recently used)
            self.cache.move_to_end(address)
            print(f"Hit: {address}")
            return True
        else:
            # Miss: add to cache
            if len(self.cache) >= self.capacity:
                # Remove the least recently used
                removed = self.cache.popitem(last=False)
                print(f"Miss: {address}, removed {removed[0]}")
            else:
                print(f"Miss: {address}")
            self.cache[address] = True
            return False

    def current_cache(self):
        # Returns current cache content (from least to most recently used)
        return list(self.cache.keys())

# Example usage
if __name__ == "__main__":
    cache = LRUCache(capacity=3)
    sequence = [1, 2, 3, 1, 4, 5, 2, 1, 3]

    hits = 0
    misses = 0

    for address in sequence:
        if cache.access(address):
            hits += 1
        else:
            misses += 1
        print("Current cache:", cache.current_cache())

    print(f"\nTotal Hits: {hits}")
    print(f"Total Misses: {misses}")


