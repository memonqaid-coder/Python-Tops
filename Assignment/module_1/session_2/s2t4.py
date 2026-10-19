#Given the following variables for a YouTube video — title, views, likes, is_premium — identify which are primitive and which are non-primitive data types, and explain your reasoning in comments.
title = "Python Programming Tutorial"  # Non-primitive (string)
views = 1000000  # primitive (integer)
likes = 50000  # primitive (integer)
is_premium = True  # primitive (boolean)
# Primitive Data Types:
# In Python, fundamental single-value types (integers, floats, booleans)
# represent raw primitive values.
#
# 1. views (int)      -> Primitive: Stores a single whole number representing the view count.
# 2. likes (int)      -> Primitive: Stores a single whole number representing total likes.
# 3. is_premium (bool)-> Primitive: Stores a single truth value (True or False).

# Non-Primitive Data Types:
# Non-primitive data types represent complex structures, collections, or sequence types.
#
# 1. title (str)      -> Non-Primitive (Sequence): Although strings are treated as basic scalar
#                        values in daily coding, in Python they are actually ordered sequence
#                        collections of individual characters (e.g., 'P', 'y', 't', 'h', 'o', 'n').
#                        They support indexing, slicing, and string methods, placing them in
#                        the category of sequence/composite types alongside lists and tuples.