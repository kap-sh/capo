"""Generated from Smithy shape ``com.amazonaws.macie2#UserIdentityRoot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class UserIdentityRoot(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the principal that performed the action. The last section of the ARN contains the name of the user or role that performed the action.</p>"""
    principal_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the entity that performed the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserIdentityRoot:
    out: UserIdentityRoot = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    return out
