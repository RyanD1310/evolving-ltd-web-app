
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]

html = (ROOT / "index.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")


def test_website_title():
    assert soup.title is not None
    assert "Evolving" in soup.title.get_text()


def test_customer_form_exists():
    assert soup.find("form") is not None


def test_name_validation():
    field = soup.find("input", id="name")
    assert field is not None
    assert field.has_attr("required")
    assert field.get("minlength") == "2"


def test_email_validation():
    field = soup.find("input", id="email")
    assert field is not None
    assert field.get("type") == "email"
    assert field.has_attr("required")


def test_message_validation():
    field = soup.find("textarea", id="message")
    assert field is not None
    assert field.has_attr("required")
    assert field.get("minlength") == "10"


def test_submit_button():
    assert soup.find("button", type="submit") is not None


def test_stylesheet():
    assert (ROOT / "Style.css").is_file()
    assert soup.find("link", href="Style.css") is not None


def test_security_policy():
    policy = soup.find(
        "meta",
        attrs={"http-equiv": "Content-Security-Policy"}
    )
    assert policy is not None


def test_accessibility():
    for field in ["name", "email", "message"]:
        assert soup.find(
            "label", attrs={"for": field}
        ) is not None
