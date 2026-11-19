def test_tuple_immutability():
    # the name t and the tuple object are two separate things.
    t = (1, 2)
    x1 = id(t)
    print("Initial tuple id:", x1)
    t = t + (3,)
    x2 = id(t)
    print("New tuple id:", x2)
    assert x1 != x2, "The tuple object is immutable, but the name t can be reassigned to a new tuple object."

def test_tuple_element_mutability():
    # Think of a tuple as holding arrows (references) to objects, 
    # not the objects themselves. Immutability means the arrows can't be moved to point somewhere else. 
    # Does that rule say anything about the object at the end of an arrow?
    t = ([1, 2], [3, 4])
    print("Initial tuple:", t)
    tuple_id = id(t)        # which tuple object the name t points to
    arrow_id = id(t[0])     # which object slot 0 points to (the "arrow")
    t[0].append(5)          # mutate the object at the END of the arrow
    assert id(t) == tuple_id, "t is still the same tuple object."
    assert id(t[0]) == arrow_id, "Slot 0 still points to the same list; the arrow did not move."
    print("Modified tuple's mutable element:", t)
    assert t == ([1, 2, 5], [3, 4]), "But the list at the end of the arrow has changed."

    # Moving an arrow (pointing a slot at a different object) is what's forbidden.
    try:
        t[0] = [9]
    except TypeError:
        pass
    else:
        assert False, "Reassigning a tuple slot should raise TypeError."

def test_identifier_uniqueness():
    L1 = [1, 2, 3]
    L2 = L1
    ID1 = id(L2)
    Lst2 = L2
    L2 = L2 + [4]
    ID2 = id(L2)
    assert ID1 != ID2, "The name L2 can be reassigned to a new list object, but the name L1 still points to the original list object."
    L3 = L2
    L2.append(5)
    try:
        print("list L1:", L1)
        print("list Lst2:", Lst2)
        print("list L3:", L3)
    except Exception as e:
        assert False, f"An exception occurred: {e}"

def test_shallow_copy():
    # remember that a container is a collection of references to objects, not the objects themselves.
    # meaning a container stores pointers to the objects it contains.
    # Shallow copy means copying the outer container, but not the inner objects.

    L1 = [[1, 2], [3, 4]]
    L2 = L1[:]
    L2[0].append(99)
    assert id(L1) != id(L2), "L1 and L2 are different list objects."
    assert id(L1[0]) == id(L2[0]), "The inner list at index 0 is the same object in both L1 and L2."
    assert L1[0] == [1, 2, 99], "Modifying a mutable element in the shallow copy affects the original list."
    print("list L1:", L1)
    print("list L2:", L2)

"""
A name/identifier is an arrow to an object. Two refinements:
- In Python, everything goes through an arrow, including ints and strings. Sharing an immutable object is harmless, because nobody can change it. Aliasing only causes surprises with mutable objects.
- Unlike C/C++ pointers, Python doesn't let you do pointer arithmetic or touch addresses directly. id() only lets you see them.
"""

if __name__ == "__main__":
    print("Running tests...")

    print("Testing tuple immutability...")
    test_tuple_immutability()

    print("Testing tuple element mutability...")
    test_tuple_element_mutability()

    print("Testing identifier uniqueness...")
    test_identifier_uniqueness()

    print("Testing shallow copy...")
    test_shallow_copy()

    print("All tests passed.")