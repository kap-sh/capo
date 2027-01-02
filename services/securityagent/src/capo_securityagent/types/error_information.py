"""Generated from Smithy shape ``com.amazonaws.securityagent#ErrorInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.error_code


class ErrorInformation(TypedDict, closed=True):
    code: NotRequired["capo_securityagent.types.error_code.ErrorCode"]
    """<p>The error code. Valid values include CLIENT_ERROR, INTERNAL_ERROR, and STOPPED_BY_USER.</p>"""
    message: NotRequired["str"]
    """<p>A message describing the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInformation:
    out: ErrorInformation = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_securityagent.types.error_code

        out["code"] = capo_securityagent.types.error_code._deserialize_json(
            data["code"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
