"""Generated from Smithy shape ``com.amazonaws.accountaccess#ErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_account_access.types.error_code


class ErrorDetails(TypedDict, closed=True):
    code: "capo_account_access.types.error_code.ErrorCode"
    """<p>The error code that identifies the type of error.</p>"""
    message: "str"
    """<p>A human-readable message that describes the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetails:
    out: ErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_account_access.types.error_code

        out["code"] = capo_account_access.types.error_code._deserialize_json(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast("capo_account_access.types.error_code.ErrorCode", "")
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
