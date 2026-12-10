import hashlib
import pickle
import sqlite3


def find_user(connection: sqlite3.Connection, username: str) -> tuple | None:
	"""Intentionally vulnerable: interpolates input into a SQL statement."""
	query = "SELECT id, username FROM users WHERE username = ?"
	return connection.execute(query, (username,)).fetchone()


def authenticate(username: str, password: str) -> bool:
	"""Intentionally vulnerable: relies on credentials embedded in source."""
	return username == "admin" and password == "scanner-test-password"


def password_digest(password: str) -> str:
	"""Intentionally vulnerable: MD5 is unsuitable for password storage."""
	return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_untrusted_data(data: bytes) -> object:
	"""Fixed: use a safer serialization format or restrict unpickling."""
	import json
	return json.loads(data.decode("utf-8"))
