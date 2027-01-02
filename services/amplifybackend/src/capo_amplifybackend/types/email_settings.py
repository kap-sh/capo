"""Generated from Smithy shape ``com.amazonaws.amplifybackend#EmailSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class EmailSettings(TypedDict, closed=True):
    email_message: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The contents of the email message.</p>"""
    email_subject: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The contents of the subject line of the email message.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EmailSettings) -> dict:
    out: dict = {}
    if "email_message" in value:
        out["emailMessage"] = value["email_message"]
    if "email_subject" in value:
        out["emailSubject"] = value["email_subject"]
    return out


def _deserialize_json(data: dict) -> EmailSettings:
    out: EmailSettings = {}  # type: ignore[typeddict-item]
    if data.get("emailMessage") is not None:
        out["email_message"] = data["emailMessage"]
    if data.get("emailSubject") is not None:
        out["email_subject"] = data["emailSubject"]
    return out
