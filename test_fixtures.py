import allure


@allure.epic('Epic')
@allure.feature('Feature')
@allure.story('Story')
@allure.title('Title')
@allure.description('Description')
def test_return_fixture(fixture_with_return):
    res = 2 + fixture_with_return
    print(res)
    assert 3 == res


@allure.feature('Feature')
@allure.story('Story 2')
@allure.title('Title 2')
@allure.description('Description 2')
def test_true():
    print('test fn')
    assert True


@allure.epic('Math')
@allure.feature('Feature math')
@allure.story('Story 2+2')
@allure.title('Title 2+2=4')
@allure.description('Description math 2+2')
def test_math():
    assert 2+2==4


@allure.epic('Math')
@allure.feature('Feature math 2')
@allure.story('Story 2/1')
@allure.title('Title 2/1!=2')
@allure.description('Description math 2/1!=2')
def test_math2():
    assert 2/1 == 2
