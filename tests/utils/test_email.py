from app.utils.email import send_email


def test_send_email():
    result = send_email("user@example.com", "Welcome", "Hello")
    assert "user@example.com" in result
