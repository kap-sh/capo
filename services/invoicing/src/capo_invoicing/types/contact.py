"""Generated from Smithy shape ``com.amazonaws.invoicing#Contact``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.email_string


class Contact(TypedDict, closed=True):
    name: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p>The name of the contact person or role.</p>"""
    email: NotRequired["capo_invoicing.types.email_string.EmailString"]
    """<p>The email address of the contact person or role.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Contact) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "email" in value:
        out["Email"] = value["email"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Contact:
    out: Contact = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Email") is not None:
        out["email"] = data["Email"]
    return out
