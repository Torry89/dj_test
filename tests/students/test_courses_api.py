import pytest
from tests.conftest import client,courses_factory

@pytest.mark.django_db
def test_get_first_course(client, courses_factory):
    course = courses_factory(_quantity=1)
    response = client.get(f'/api/v1/courses/{course[0].id}/')
    assert response.status_code == 200

@pytest.mark.django_db
def test_list_courses(client, courses_factory):
    courses = courses_factory(_quantity=5)
    response = client.get('/api/v1/courses/')
    data = response.json()
    assert response.status_code == 200
    assert len(data) == len(courses)

@pytest.mark.django_db
def test_search_courses_by_id(client, courses_factory):
    courses = courses_factory(_quantity=10)
    target = courses[1]
    response = client.get(f'/api/v1/courses/?id={target.id}')
    assert response.status_code == 200
    data = response.json()
    item = data['results'] if isinstance(data, dict) else data
    assert len(item) == 1
    assert item[0]['id'] == target.id

@pytest.mark.django_db
def test_search_courses_by_name(client, courses_factory):
    courses = courses_factory(_quantity=10)
    target = courses[1]
    response = client.get(f'/api/v1/courses/?name={target.name}')
    assert response.status_code == 200
    data = response.json()
    item = data['results'] if isinstance(data, dict) else data
    assert len(item) == 1
    assert item [0]['name'] == target.name


@pytest.mark.django_db
def test_create_course(client,):
    courses = {'name' : "Course 1", 'students': []}
    response = client.post('/api/v1/courses/', data=courses)
    assert response.status_code == 201



@pytest.mark.django_db
def test_update_course(client, courses_factory):
    courses = courses_factory(_quantity=10)
    target = courses[1]
    data = {'name' : "Course 1", 'students': []}
    response = client.put(f'/api/v1/courses/{target.id}/', data=data)
    assert response.status_code == 200
    courses[1].refresh_from_db()
    assert courses[1].name == "Course 1"


@pytest.mark.django_db
def test_delete_course(client, courses_factory):
    courses = courses_factory(_quantity=10)
    target = courses[1]
    response = client.delete(f'/api/v1/courses/{target.id}/')
    assert response.status_code == 204