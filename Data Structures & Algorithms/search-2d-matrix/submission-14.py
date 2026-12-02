class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Grab dimensions — COLS is the divisor for all index math
        ROWS, COLS = len(matrix), len(matrix[0])
        # Search space is the flat index range [0, m·n - 1] — inclusive on both ends. Total cells = ROWS * COLS, Valid flat indices = 0 .. (ROWS*COLS - 1). Forgetting the -1 lets mid reach ROWS*COLS, producing row = ROWS → matrix[ROWS] → IndexError. It's the inclusive-bound convention from the previous problem: r must be the last valid index, which pairs with while l <= r.
        left, right = 0, (ROWS * COLS) - 1

        while left <= right:
            # Find Overflow-safe midpoint of the flat range
            mid = left + (right - left) // 2
            # Convert flat index → 2-D coordinates: // gives the row, % gives the column. row = mid // COLS  → "how many COMPLETE rows fit before me?". col = mid % COLS → "how far into my row am I?"
            row, col = mid // COLS, mid % COLS
            # Fetch the actual value at that cell
            val = matrix[row][col]

            # Found it
            if val == target:
                return True
            # Too large → target is earlier → discard right half and mid
            elif val > target:
                right = mid - 1
            # Too small → target is later in the flattened order → discard left half and mid
            else:
                left = mid + 1
        # Pointers crossed — target isn't in the matrix
        return False

        # TC: O(log(m . n)) -> The search space is m·n virtual indices, halved every iteration → log₂(m·n) steps. Each step does O(1) work (one division, one modulo, one comparison)
        # SC: O(1) -> Only l, r, mid, row, col — we never materialize the flattened array. That's the whole point of "virtual" flattening

        # Solution Description: The two constraints together mean the matrix is really one sorted array wrapped into rows. Reading it left-to-right, top-to-bottom gives a fully ascending sequence. So we binary search over the virtual flat index range [0, m·n - 1] as if the matrix were a flat array, and convert each midpoint into a real (row, col) on the fly: row = mid // n, col = mid % n. Everything else is textbook binary search — compare, discard half, repeat.
        
        

        # ----- Deep Dive -----

        # Why the matrix is effectively one sorted 1D array -> 

                # The matrix has a special property: each row is sorted, AND each row's first element >
                # the previous row's last element. This means if you read the matrix ROW BY ROW (left to
                # right, top to bottom), you get ONE FULLY SORTED sequence.

                #     matrix = [[1, 3, 5],
                #             [7, 9, 11],
                #             [13, 15, 17]]
                #     read row by row: 1, 3, 5, 7, 9, 11, 13, 15, 17 → fully sorted! ✓

                # So the matrix is LOGICALLY a 1D sorted array of m·n elements — we just don't physically
                # flatten it. Binary search works on any sorted sequence, so we can binary-search this
                # "virtual" flattened array directly.

                #     virtual indices: 0, 1, 2, 3, 4, 5, 6, 7, 8 map to the cells in reading order.
                #     l = 0, r = m·n - 1 → the full virtual array range.

                # The key realization: DON'T treat it as a 2D search problem (searching rows then columns).
                # Treat it as a 1D binary search over m·n virtual indices, converting each index to a
                # (row, col) on the fly. This gives O(log(m·n)) — searching the whole matrix in one binary
                # search.

                #     (why not binary-search the rows, then binary-search within a row? that works too —
                #     O(log m + log n) = O(log(m·n)) — but the single flattened binary search is cleaner,
                #     one loop instead of two.)
        


        # Why row = mid // cols and col = mid % cols (the index conversion) ->

                # We binary-search over 1D virtual indices (mid), but the data lives in a 2D matrix. We
                # need to CONVERT a 1D index into its (row, col) position. The arithmetic:

                #     row = mid // cols   (integer division by the number of columns)
                #     col = mid % cols    (remainder when divided by the number of columns)

                # Why this works: in row-major (reading) order, each row has `cols` elements. So:
                #     - DIVIDING the flat index by cols tells you which ROW you're in (how many full rows
                #     came before) → mid // cols.
                #     - the REMAINDER tells you the position WITHIN that row (the column) → mid % cols.

                #     cols = 3. flat index 7:
                #     row = 7 // 3 = 2 (you're in row 2, after 2 full rows of 3 = 6 elements).
                #     col = 7 % 3 = 1 (position 1 within row 2).
                #     → matrix[2][1]. In the example [[1,3,5],[7,9,11],[13,15,17]], that's 15 — the
                #     8th element (index 7) in reading order. ✓

                # This is the standard "1D index ↔ 2D coordinates" conversion for a row-major grid:
                #     flat index → (index // width, index % width).
                #     (reverse: (row, col) → row * cols + col.)

                # The "// cols" and "% cols" (dividing by the number of COLUMNS, the row width) is what
                # makes it correct — a common off-by-source-of-confusion is dividing by rows instead.
                # Always divide by the ROW WIDTH (cols).

            

        # Why it's otherwise just standard binary search ->

                # Apart from the index conversion, this is CLASSIC binary search for a target:
                #     - l <= r: the standard "search while the range is valid" condition (we're looking
                #     for an EXACT target, so l <= r, returning True on found or False when exhausted).
                #     - mid = (l + r) // 2: the midpoint.
                #     - val == target → found → True.
                #     - val < target → target is in the RIGHT half → l = mid + 1.
                #     - val > target → target is in the LEFT half → r = mid - 1.
                #     - loop exhausts (l > r) → target not present → False.

                # The ONLY adaptation for 2D is fetching the value: instead of arr[mid], we compute
                # (row, col) from mid and read matrix[row][col]. Everything else is the find-a-target
                # binary search you know.

                #     this is why the problem is "easy once you see it" — it's not a new algorithm, just
                #     standard binary search with a 1D→2D index conversion layered in. The hard part is
                #     the REFRAME (part 1), not the search.
        


        # Why rows * cols - 1 is the right initial r ->

                # The virtual flattened array has rows * cols total elements (every cell). Its indices run
                # from 0 to (rows * cols - 1) — just like any array of size N has indices 0 to N-1.

                #     r = rows * cols - 1 → the LAST valid virtual index (the bottom-right cell).

                #     e.g. 3×3 matrix: 9 cells, indices 0..8. r = 3*3 - 1 = 8. ✓ (index 8 = matrix[2][2],
                #     the bottom-right element 17.)

                # Why the -1? Because indices are 0-based: an array of N elements has its last index at
                # N-1, not N. Using r = rows * cols (without -1) would set r one past the end → index
                # out of bounds when mid reaches it. 

                # So r = rows * cols - 1 correctly bounds the search to valid cells. Combined with l = 0,
                # the range [0, rows*cols - 1] covers exactly all the matrix's cells in reading order.






        
