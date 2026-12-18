"""Time Based Key-Value Store

Design TimeMap to store string values by key and timestamp. Calls to
set(key, value, timestamp) arrive in strictly increasing timestamp order.
get(key, timestamp) returns the value for that key at the latest recorded
timestamp at or before the query time, or an empty string if none qualifies.

Append values in timestamp order. During binary search, remember each
qualifying value and look to the right for a newer one.
Time O(1) expected amortized for set and O(log(m + 1)) for get, where m is
the number of entries for the key. Total storage O(n) for n entries.

"""


class TimeMap:
    def __init__(self) -> None:
        self._history: dict[str, list[tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        entries = self._history.setdefault(key, [])
        entries.append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self._history.get(key)
        if not entries:
            return ""

        latest_value = ""
        low, high = 0, len(entries) - 1
        while low <= high:
            middle = (low + high) // 2
            entry_timestamp, entry_value = entries[middle]
            if entry_timestamp <= timestamp:
                latest_value = entry_value
                low = middle + 1
            else:
                high = middle - 1
        return latest_value


if __name__ == "__main__":
    store = TimeMap()
    store.set("color", "red", 2)
    store.set("color", "blue", 5)

    query_times = (1, 2, 4, 5, 9)
    print([store.get("color", time) for time in query_times])
    print(store.get("missing", 8))
