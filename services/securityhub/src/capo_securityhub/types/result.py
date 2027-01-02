"""Generated from Smithy shape ``com.amazonaws.securityhub#Result``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.account_id
    import capo_securityhub.types.non_empty_string


class Result(TypedDict, closed=True):
    account_id: NotRequired["capo_securityhub.types.account_id.AccountId"]
    """<p>An Amazon Web Services account ID of the account that was not processed.</p>"""
    processing_result: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The reason that the account was not processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Result:
    out: Result = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("ProcessingResult") is not None:
        out["processing_result"] = data["ProcessingResult"]
    return out
