import pytest
from pydantic import ValidationError
from question import Question
def test_valid_question():
    q=Question(1,"Who is Deadpool?",["Hero","Villain","Anti-Hero",'None'],"Anti-Hero")
    assert q.answer == "Anti-Hero"
def test_invalid_answer():
    with pytest.raises(ValueError):
        Question(1,"Who is Deadpool?",["Hero","Anti-Hero"],"Alien")
def test_invalid_id():
    with pytest.raises(ValueError):
        Question(-1,"Who is Deadpool?",["Hero","Villain","Anti-Hero",'None'],"Anti-Hero")