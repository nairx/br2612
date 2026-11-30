from p6 import *
def test_username(monkeypatch):
    monkeypatch.setenv("USER","Amy")
    assert get_username()=="Amy"

# def test_dbpassword():
#     assert get_DBPassword()=="root"