"""
================================================================
Lecture 5 Code Practice: Playlist Editor with Undo
Difficulty: Medium
Allowed tools: Lectures 1-5 only
    (branching, loops, strings, functions, tuples, lists)
================================================================

----------------------------------------------------------------
Problem Statement
----------------------------------------------------------------
You are building the "edit history" feature of a music app.

A playlist is a list of song names (strings). The user performs a
sequence of edit operations on it. After EVERY operation, the app
saves a snapshot of the playlist so the user can look back at how it
changed over time.

Write a function

    edit_history(playlist, ops)

that applies the operations in `ops`, in order, starting from
`playlist`, and returns the full history of snapshots.

Each operation is a tuple whose first element names the operation:

    ("add", song)         Append `song` to the end of the playlist.

    ("remove_all", song)  Remove EVERY occurrence of `song` from the
                          playlist. If `song` is not in the playlist,
                          nothing changes.

    ("swap", i, j)        Swap the songs at positions i and j
                          (0-based). i may equal j.

    ("undo",)             Undo the most recent edit that has not
                          already been undone, restoring the playlist
                          to exactly what it was before that edit.
                          If there is nothing left to undo, nothing
                          changes.

"add", "remove_all", and "swap" each count as an EDIT, even when they
leave the playlist unchanged (e.g. removing a song that is not there,
or swapping a position with itself). "undo" is NOT an edit, and an
undo cannot itself be undone.

----------------------------------------------------------------
Input / Output Specification
----------------------------------------------------------------
Input:
    playlist : list of str    the starting playlist
    ops      : list of tuple  each tuple in one of the 4 forms above

Output:
    history  : list of (list of str), with len(ops) + 1 snapshots
        history[0]  = the playlist before any operation
        history[k]  = the playlist right after the k-th operation,
                      i.e. after ops[k - 1]

Requirements:
    1. Your function must NOT modify the caller's `playlist`.
    2. Every snapshot must be its own separate list. After the
       function returns, changing any one snapshot (or the caller's
       `playlist`) must not change any other snapshot.

----------------------------------------------------------------
Constraints
----------------------------------------------------------------
    0 <= len(playlist) <= 100
    0 <= len(ops)      <= 100
    Song names are non-empty strings; the same song may appear
    more than once in a playlist.
    For ("swap", i, j): 0 <= i, j < current length of the playlist
    (swap indices are always valid).
    Use only what we have covered in Lectures 1-5:
    no dictionaries, sets, imports, or recursion.

----------------------------------------------------------------
Examples
----------------------------------------------------------------
Example 1
    playlist = ["A", "B", "C"]
    ops      = [("add", "D"), ("swap", 0, 3), ("remove_all", "B")]

    edit_history(playlist, ops) returns
    [["A", "B", "C"],
     ["A", "B", "C", "D"],
     ["D", "B", "C", "A"],
     ["D", "C", "A"]]

    Afterwards, playlist is still ["A", "B", "C"].

Example 2
    playlist = ["X", "X", "Y", "X", "X"]
    ops      = [("remove_all", "X")]

    edit_history(playlist, ops) returns
    [["X", "X", "Y", "X", "X"],
     ["Y"]]

Example 3
    playlist = ["A"]
    ops      = [("add", "B"), ("add", "C"), ("undo",), ("swap", 0, 1),
                ("undo",), ("undo",), ("undo",)]

    edit_history(playlist, ops) returns
    [["A"],              # start
     ["A", "B"],         # add B
     ["A", "B", "C"],    # add C
     ["A", "B"],         # undo -> undoes "add C"
     ["B", "A"],         # swap 0, 1
     ["A", "B"],         # undo -> undoes the swap
     ["A"],              # undo -> undoes "add B"
     ["A"]]              # undo -> nothing left to undo, no change
"""

import copy

def edit_history(playlist, ops):
    cur_pList = copy.deepcopy(playlist)
    i= 0
    history = [[x for x in cur_pList]]
    track_temp = [[x for x in cur_pList]]
    while i < len(ops):
        match ops[i][0]:
            case "add":
                cur_pList.append(ops[i][1])
                track_temp.append(copy.deepcopy(cur_pList))
            case "remove_all":
                cur_pList = [x for x in cur_pList if x != ops[i][1]]
                track_temp.append(copy.deepcopy(cur_pList))
            case "swap":
                if ops[i][1] == ops[i][2]:
                    cur_pList = [x for x in cur_pList] # a fresh copy of the current playlist
                else:
                    temp = cur_pList [ops[i][1]]
                    cur_pList[ops[i][1]] = cur_pList [ops[i][2]]
                    cur_pList [ops[i][2]] = temp
                track_temp.append(copy.deepcopy(cur_pList))
            case "undo":
                if len(track_temp)==1 and ops[i][0] == "undo":
                    print ("nothing left to undo, no change")
                else:
                    track_temp.pop()
                    cur_pList = [x for x in track_temp[-1]]           
        history.append(copy.deepcopy(cur_pList))
        i += 1

    return history

