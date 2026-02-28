# Name: Danielle Wilson
# OSU Email: wilsond5@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 5
# Due Date: 3/2/2026
# Description: Implementation of a MinHeap class using a DynamicArray. Includes o(N) heap construction and Heapsort.


from dynamic_array import *


class MinHeapException(Exception):
    """
    Custom exception to be used by MinHeap class
    DO NOT CHANGE THIS CLASS IN ANY WAY
    """
    pass


class MinHeap:
    def __init__(self, start_heap=None):
        """
        Initialize a new MinHeap
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._heap = DynamicArray()

        # populate MinHeap with initial values (if provided)
        # before using this feature, implement add() method
        if start_heap:
            for node in start_heap:
                self.add(node)

    def __str__(self) -> str:
        """
        Return MinHeap content in human-readable form
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        heap_data = [self._heap[i] for i in range(self._heap.length())]
        return "HEAP " + str(heap_data)

    def add(self, node: object) -> None:
        """
        Adds a new object to the MinHeap while maintaining heap property.
        """
        self._heap.append(node)
        cur_idx = self._heap.length() - 1

        while cur_idx > 0:
            parent_idx = (cur_idx - 1) // 2
            # if child is smaller, swap
            if self._heap.get_at_index(cur_idx) < self._heap.get_at_index(parent_idx):
                temp = self._heap.get_at_index(cur_idx)
                self._heap.set_at_index(cur_idx, self._heap.get_at_index(parent_idx))
                self._heap.set_at_index(parent_idx, temp)
                cur_idx = parent_idx
            else:
                break

    def is_empty(self) -> bool:
        """
        Returns True if the heap is empty, otherwise returns False.
        """
        return self._heap.length() == 0

    def get_min(self) -> object:
        """
        Returns the minimum key without remove it, and raises exception if empty.
        """
        if self.is_empty():
            raise MinHeapException()
        return self._heap.get_at_index(0)

    def remove_min(self) -> object:
        """
        Removes and returns the minimum key, and raises exception if empty.
        """
        if self.is_empty():
            raise MinHeapException()

        # Save the min value to return later
        min_val = self._heap.get_at_index(0)
        last_idx = self._heap.length() - 1

        # Move the last element to the root and remove the last index
        self._heap.set_at_index(0, self._heap.get_at_index(last_idx))
        self._heap.remove_at_index(last_idx)

        # Percolate down to restore heap property.
        if not self.is_empty():
            _percolate_down(self._heap, 0, self._heap.length())

        return min_val

    def build_heap(self, da: DynamicArray) -> None:
        """
        Builds a MinHeap from a Dynamic Array in O(N) time.
        """
        # Clear current heap and copy elements from DA to avoid referencing the same memory.
        self._heap = DynamicArray()
        for i in range(da.length()):
            self._heap.append(da.get_at_index(i))

        start_idx = (self._heap.length() // 2) - 1
        for i in range(start_idx, -1, -1):
            _percolate_down(self._heap, i, self._heap.length())

    def size(self) -> int:
        """
        Returns the nuber of items currently stored in the heap.
        """
        return self._heap.length()

    def clear(self) -> None:
        """
        Clears the contents of the heap.
        """
        self._heap = DynamicArray()


def heapsort(da: DynamicArray) -> None:
    """
    Sorts the content in non-ascending order in place using Heapsort.
    """
    # Build a max heap in place to sort in non-ascending order.
    length = da.length()
    if length <= 1:
        return

    for i in range((length // 2) - 1, -1, -1):
        _percolate_down(da, i, length)

    # Repeatedly remove the minimum and move it to the end.
    for i in range(length - 1, 0, -1):
        root_val = da.get_at_index(0)
        end_val = da.get_at_index(i)

        da.set_at_index(0, end_val)
        da.set_at_index(i, root_val)

        _percolate_down(da, 0, i)

def _percolate_down(da: DynamicArray, parent: int, size: int) -> None:
    """
    Internal helper to percolate down within a specific range for heapsort.
    """
    while True:
        left = 2 * parent + 1
        right = 2 * parent + 2
        smallest = parent

        # Check if left child is smaller.
        if left < size and da.get_at_index(left) < da.get_at_index(smallest):
            smallest = left

        # Check if right child is smaller.
        if right < size and da.get_at_index(right) < da.get_at_index(smallest):
            smallest = right

        if smallest != parent:
            temp_parent_val = da.get_at_index(parent)
            temp_child_val = da.get_at_index(smallest)

            da.set_at_index(parent, temp_child_val)
            da.set_at_index(smallest, temp_parent_val)

            parent = smallest
        else:
            break


# ------------------- BASIC TESTING -----------------------------------------


if __name__ == '__main__':

    print("\nPDF - add example 1")
    print("-------------------")
    h = MinHeap()
    print(h, h.is_empty())
    for value in range(300, 200, -15):
        h.add(value)
        print(h)

    print("\nPDF - add example 2")
    print("-------------------")
    h = MinHeap(['fish', 'bird'])
    print(h)
    for value in ['monkey', 'zebra', 'elephant', 'horse', 'bear']:
        h.add(value)
        print(h)

    print("\nPDF - is_empty example 1")
    print("-------------------")
    h = MinHeap([2, 4, 12, 56, 8, 34, 67])
    print(h.is_empty())

    print("\nPDF - is_empty example 2")
    print("-------------------")
    h = MinHeap()
    print(h.is_empty())

    print("\nPDF - get_min example 1")
    print("-----------------------")
    h = MinHeap(['fish', 'bird'])
    print(h)
    print(h.get_min(), h.get_min())

    print("\nPDF - remove_min example 1")
    print("--------------------------")
    h = MinHeap([1, 10, 2, 9, 3, 8, 4, 7, 5, 6])
    while not h.is_empty() and h.is_empty() is not None:
        print(h, end=' ')
        print(h.remove_min())

    print("\nPDF - build_heap example 1")
    print("--------------------------")
    da = DynamicArray([100, 20, 6, 200, 90, 150, 300])
    h = MinHeap(['zebra', 'apple'])
    print(h)
    h.build_heap(da)
    print(h)

    print("--------------------------")
    print("Inserting 500 into input DA:")
    da[0] = 500
    print(da)

    print("Your MinHeap:")
    print(h)
    if h.get_min() == 500:
        print("Error: input array and heap's underlying DA reference the same object in memory")

    print("\nPDF - size example 1")
    print("--------------------")
    h = MinHeap([100, 20, 6, 200, 90, 150, 300])
    print(h.size())

    print("\nPDF - size example 2")
    print("--------------------")
    h = MinHeap([])
    print(h.size())

    print("\nPDF - clear example 1")
    print("---------------------")
    h = MinHeap(['monkey', 'zebra', 'elephant', 'horse', 'bear'])
    print(h)
    print(h.clear())
    print(h)

    print("\nPDF - heapsort example 1")
    print("------------------------")
    da = DynamicArray([100, 20, 6, 200, 90, 150, 300])
    print(f"Before: {da}")
    heapsort(da)
    print(f"After:  {da}")

    print("\nPDF - heapsort example 2")
    print("------------------------")
    da = DynamicArray(['monkey', 'zebra', 'elephant', 'horse', 'bear'])
    print(f"Before: {da}")
    heapsort(da)
    print(f"After:  {da}")
