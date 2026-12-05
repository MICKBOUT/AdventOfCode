def value(start: int, button: int) -> int:
	return start * 10 + button

def mult(start: int, button: int) -> int:
	return start * button

def div(start: int, button: int) -> int:
	return start // button

def repl(start: int, v1: str, v2: str) -> int:
	s = str(start)
	s.replace(v1, v2)
	return int(s) 

def octa(start: int) -> int:
	return int(oct(start))

def bskp(start: int) -> int:
	return start // 10