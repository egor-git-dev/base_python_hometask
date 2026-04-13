from dataclasses import dataclass, field
from itertools import batched
from typing import Iterable, TypeAlias

SomeRemoteData: TypeAlias = int


@dataclass
class Query:
    per_page: int = 3
    page: int = 1


@dataclass
class Page:
    per_page: int = 3
    results: Iterable[SomeRemoteData] = field(default_factory=list)
    next: int | None = None


def request(query: Query) -> Page:
    data = [i for i in range(0, 10)]
    chunks = list(batched(data, query.per_page))
    return Page(
        per_page=query.per_page,
        results=chunks[query.page - 1],
        next=query.page + 1 if query.page < len(chunks) else None,
    )


class RetrieveRemoteData:
    def __init__(self, per_page) -> None:
        self.per_page = per_page
        
    def __iter__(self):
        page_number = 1
        while True:
            page = request(Query(self.per_page, page=page_number))
            for obj in page.results:
                yield obj
            if page.next is None:
                page_number = None
                break
            page_number = page.next
        
        


class Fibo:
    def __init__(self, n) -> None:
        self.n = n
        self.a = 0
        self.b = 1
        self.count = 0
    
    def __iter__(self):
        return self
        
    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        result = self.a
        self.count += 1
        self.a, self.b = self.b, self.a + self.b
        return result
