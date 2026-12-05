from typing import TypeVar, List, Callable, Any
import random

T = TypeVar('T')

def in_place_merge_sort(arr: List[T], compare: Callable[[T, T], bool] = lambda a, b: a < b) -> None:
    """Sorts the list in-place using In-place Merge Sort."""
    def merge(start: int, mid: int, end: int):
        left = arr[start:mid + 1]
        right = arr[mid + 1:end + 1]
        i = j = 0
        k = start
        while i < len(left) and j < len(right):
            if compare(left[i], right[j]):
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]; i += 1; k += 1
        while j < len(right):
            arr[k] = right[j]; j += 1; k += 1

    def sort(start: int, end: int):
        if start < end:
            mid = (start + end) // 2
            sort(start, mid)
            sort(mid + 1, end)
            merge(start, mid, end)

    sort(0, len(arr) - 1)

def is_sorted(arr: List[T], compare: Callable[[T, T], bool] = lambda a, b: a < b) -> bool:
    for i in range(len(arr) - 1):
        if compare(arr[i + 1], arr[i]):
            return False
    return True

def bogosort(arr: List[T], compare: Callable[[T, T], bool] = lambda a, b: a < b) -> None:
    """Sorts the list in-place using Bogosort (random shuffle)."""
    while not is_sorted(arr, compare):
        random.shuffle(arr)