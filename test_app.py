from app import add,subtract,multiply,divide

def test_add():
  assert add(2,3) == 5

def test_subtract():
  assert subtract(7,6) == 1

def test_multiply():
  assert multiply(3,6) == 18

def test_divide():
  assert divide(45,5) == 9