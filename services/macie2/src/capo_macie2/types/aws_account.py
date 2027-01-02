"""Generated from Smithy shape ``com.amazonaws.macie2#AwsAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class AwsAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the Amazon Web Services account.</p>"""
    principal_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the entity that performed the action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AwsAccount:
    out: AwsAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    return out
