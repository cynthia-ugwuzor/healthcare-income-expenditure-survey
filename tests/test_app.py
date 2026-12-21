import pytest
from werkzeug.datastructures import MultiDict
from app import app, parse_user
from models import User

def test_health():
    assert app.test_client().get('/health').json == {'status':'ok'}

def test_home():
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert b'Healthcare Product Research Survey' in response.data

def test_valid_form():
    form = MultiDict({'age':'32','gender':'Female','total_income':'4500','check_healthcare':'on','amount_healthcare':'200'})
    user = parse_user(form)
    assert isinstance(user, User)
    assert user.expenses['healthcare'] == 200
    assert user.expenses['utilities'] == 0

def test_negative_expense():
    with pytest.raises(ValueError):
        parse_user(MultiDict({'age':'32','gender':'Male','total_income':'100','check_healthcare':'on','amount_healthcare':'-2'}))

def test_missing_selected_amount():
    with pytest.raises(ValueError):
        parse_user(MultiDict({'age':'32','gender':'Male','total_income':'100','check_healthcare':'on'}))

def test_invalid_age():
    with pytest.raises(ValueError):
        User(age=12, gender='Male', total_income=100, expenses={c:0 for c in ('utilities','entertainment','school_fees','shopping','healthcare')})
