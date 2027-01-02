"""Generated from Smithy shape ``com.amazonaws.codecommit#UserInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.date
    import capo_codecommit.types.email
    import capo_codecommit.types.name


class UserInfo(TypedDict, closed=True):
    name: NotRequired["capo_codecommit.types.name.Name"]
    """<p>The name of the user who made the specified commit.</p>"""
    email: NotRequired["capo_codecommit.types.email.Email"]
    """<p>The email address associated with the user who made the commit, if any.</p>"""
    date: NotRequired["capo_codecommit.types.date.Date"]
    """<p>The date when the specified commit was commited, in timestamp format with GMT offset.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UserInfo:
    out: UserInfo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("date") is not None:
        out["date"] = data["date"]
    return out
