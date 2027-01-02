"""Generated from Smithy shape ``com.amazonaws.pinpointemail#CreateEmailIdentityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.identity
    import capo_pinpoint_email.types.tag_list


class CreateEmailIdentityRequest(TypedDict, closed=True):
    email_identity: "capo_pinpoint_email.types.identity.Identity"
    """<p>The email address or domain that you want to verify.</p>"""
    tags: NotRequired["capo_pinpoint_email.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) that you want to associate with the email identity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEmailIdentityRequest) -> dict:
    out: dict = {}
    out["EmailIdentity"] = value["email_identity"]
    if "tags" in value:
        import capo_pinpoint_email.types.tag_list

        out["Tags"] = capo_pinpoint_email.types.tag_list._serialize_json(value["tags"])
    return out
