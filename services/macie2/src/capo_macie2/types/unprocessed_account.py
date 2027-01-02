"""Generated from Smithy shape ``com.amazonaws.macie2#UnprocessedAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.error_code


class UnprocessedAccount(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the account that the request applies to.</p>"""
    error_code: NotRequired["capo_macie2.types.error_code.ErrorCode"]
    """<p>The source of the issue or delay in processing the request.</p>"""
    error_message: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The reason why the request hasn't been processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedAccount:
    out: UnprocessedAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("errorCode") is not None:
        import capo_macie2.types.error_code

        out["error_code"] = capo_macie2.types.error_code._deserialize_json(
            data["errorCode"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
