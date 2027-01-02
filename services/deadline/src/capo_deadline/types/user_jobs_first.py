"""Generated from Smithy shape ``com.amazonaws.deadline#UserJobsFirst``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.string


class UserJobsFirst(TypedDict, closed=True):
    user_identity_id: "capo_deadline.types.string.String"
    """The user's ID."""


# --- restJson1 ser/de ---
def _serialize_json(value: UserJobsFirst) -> dict:
    out: dict = {}
    out["userIdentityId"] = value["user_identity_id"]
    return out
