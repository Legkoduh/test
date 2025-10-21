import pytest


@pytest.fixture
def fixture_with_return():
    return 1


@pytest.fixture(autouse=True, scope='function')
def yield_fixture():
    print('yield')
    yield 3