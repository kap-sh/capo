"""Generated from Smithy shape ``com.amazonaws.appsync#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.error_message


class ErrorDetail(TypedDict, closed=True):
    message: NotRequired["capo_appsync.types.error_message.ErrorMessage"]
    """<p>The error payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
