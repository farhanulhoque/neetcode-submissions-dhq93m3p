class TimeMap:

    def __init__(self):
        # Initialize a hashmap: each key maps to a list of [value, timestamp] pairs in chronological order
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # First time seeing this key → initialize an empty list
        if key not in self.store:
            self.store[key] = []
        # Append the new entry. Since timestamps increase, the list stays sorted automatically
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # result is set to default answer "" — returned if no timestamp qualifies
        result = ""
        # Fetch this key's list; .get(key, []) safely returns empty [] if key is unknown
        values = self.store.get(key, [])

        # Set binary search bounds over the values list
        left, right = 0, len(values) - 1
        while left <= right:
            # Find Overflow-safe midpoint
            mid = left + (right - left) // 2

            # Does this entry's timestamp qualify (≤ the query)? If Yes — it's a valid candidate, save its value
            if values[mid][1] <= timestamp:
                result = values[mid][0]
                # a later timestamp might also qualify → search right for a better one
                left = mid + 1
            # Timestamp (values[mid][1]) too large — this entry is in the future → search left
            else:
                right = mid - 1
        # Return the best candidate found, or "" if none
        return result
    
    # TC: set -> O(1), Dictionary lookup O(1) + list append O(1) amortized. No sorting — timestamps arrive in order
    #     get -> O(log n), Binary search over that key's list, where n = entries for that key (not total entries). Each step is O(1)
    # SC: O(m · n) -> m is the number of distinct keys, n is the total number of values associated with a key — every set call stores one [value, timestamp] pair. Total space = total number of set calls

    # Solution Description: Store each key in a hash map pointing to a list of [value, timestamp] pairs. Because set is called with strictly increasing timestamps, appending keeps each list sorted by timestamp for free — no insertion sort, no re-sorting. For get, we need the value at the largest timestamp ≤ the query. That's a predecessor search: binary search the key's list, and whenever values[mid]'s timestamp qualifies, record it as a candidate and move right to look for an even later (better) one. If it doesn't qualify, move left. When the loop ends, res holds the value from the latest qualifying timestamp — or "" if none ever qualified.
    
    

    # ----- Deep Dive -----

    # Why get is a binary search for the "floor" (largest timestamp ≤ target) -> 

            # get(key, timestamp) must return the value whose timestamp is the LARGEST one that's
            # still ≤ the query timestamp. This is a "FLOOR" search — not "find exactly this
            # timestamp," but "find the closest one at or before it."

            #     why? the value "as of time T" is whatever was most recently set at or before T. If
            #     you set at times 1, 5, 10 and query at T=7, the answer is the value from time 5 (the
            #     most recent set that happened by time 7).

            #     timestamps are sorted (increasing), so we binary-search for the floor of `timestamp`:
            #     - values[mid][0] <= timestamp: this entry is VALID (its time is at or before the
            #     query). It's a candidate answer — but maybe a LATER valid one exists, so record it
            #     (res = value) and search RIGHT (l = mid + 1) for a larger-but-still-valid timestamp.
            #     - values[mid][0] > timestamp: this entry is TOO LATE (after the query). Discard it
            #     and everything to its right → search LEFT (r = mid - 1).

            #     we keep the LAST valid candidate we found. Since we move right on every valid hit,
            #     res ends up holding the value at the largest timestamp ≤ query — the floor. 

            # This is the "find the largest element ≤ target" binary-search variant (floor search), as
            # opposed to exact-match. The record-and-search-right pattern finds the boundary.
    


    # Why we can binary-search at all — timestamps are sorted by construction ->

            # Binary search requires the data to be SORTED. Here, the per-key list of [timestamp,
            # value] entries is sorted BY TIMESTAMP — but why?

            #     the problem guarantees set() is called with STRICTLY INCREASING timestamps for each
            #     key. So every new entry has a larger timestamp than all previous ones for that key.
            #     Appending them to a list therefore keeps the list sorted by timestamp automatically.

            #     key "foo": set at t=1, then t=5, then t=10 → list = [[1,...],[5,...],[10,...]] →
            #     already sorted ascending. ✓

            # Because the list is sorted by timestamp, we can binary-search it in get() — O(log n) per
            # query. If timestamps could arrive OUT OF ORDER, the list wouldn't be sorted, and we'd
            # either have to sort it (or insert in order) before binary-searching.

            #     this is why set() is a trivial O(1) append: the increasing-timestamp guarantee means
            #     no sorting is needed — the data arrives pre-sorted.

            # The sorted-by-construction property is what makes the whole design efficient: O(1) set,
            # O(log n) get, no sorting ever required.
    


    # Why res is updated on valid hits and returned (handling "no answer") ->

            # We track res as "the best valid value found so far," initialized to "" (the required
            # answer when NO timestamp is ≤ the query).

            #     on each VALID entry (timestamp ≤ query), we update res to that entry's value and keep
            #     searching right. So res always holds the value of the LATEST valid timestamp seen —
            #     and since binary search converges on the floor, the final res is exactly the floor's
            #     value.

            #     if NO entry is valid (all timestamps are AFTER the query, or the key has no entries),
            #     the "if" never fires → res stays "" → we return "". This handles:
            #     - query time before ALL set times (e.g. query t=0 when earliest set is t=1) → "".
            #     - key never set → values is empty (defaultdict gives []), loop doesn't run → "".

            #     query t=0, entries at [1,5,10]: every mid has timestamp > 0 → "if" never true → res
            #     stays "" → return "". ✓

            # So res serves double duty: it accumulates the floor candidate AND defaults to "" for the
            # no-valid-timestamp case. The record-on-valid-hit pattern naturally produces the floor,
            # and the "" init covers the not-found case for free.
    


    # Why defaultdict(list) and the per-key list design ->

            # The design: a hashmap from key to a LIST of [timestamp, value] entries (sorted by time).

            #     WHY A DICT: get and set are per-KEY — we need to find a key's entries in O(1). A dict
            #     (hashmap) gives O(1) key lookup. Keys are independent; each has its own timeline.

            #     WHY A LIST PER KEY: within a key, entries are time-ordered and we binary-search them.
            #     A sorted list (kept sorted by the append + increasing-timestamp guarantee) supports
            #     O(log n) binary search.

            #     WHY defaultdict(list): if we get() or set() a key not yet seen, defaultdict auto-
            #     creates an empty list for it — no "if key not in store" boilerplate. For get on an
            #     unknown key, store[key] returns [] → the loop doesn't run → returns "". For set, it
            #     auto-creates the list to append to.

            #     store = {
            #         "foo": [[1,"a"], [5,"b"], [10,"c"]],   ← foo's timeline, sorted
            #         "bar": [[2,"x"]],                        ← bar's timeline
            #     }

            # This "dict of sorted lists" is the clean structure for "per-key time series with
            # point-in-time queries": O(1) key access, O(log n) time lookup within a key. The
            # defaultdict removes empty-key edge cases.







