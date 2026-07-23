import pytest

from books import BooksCollector

@pytest.fixture
def collect():
    return BooksCollector()