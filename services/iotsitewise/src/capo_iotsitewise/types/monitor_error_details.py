"""Generated from Smithy shape ``com.amazonaws.iotsitewise#MonitorErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.monitor_error_code
    import capo_iotsitewise.types.monitor_error_message


class MonitorErrorDetails(TypedDict, closed=True):
    code: NotRequired["capo_iotsitewise.types.monitor_error_code.MonitorErrorCode"]
    """<p>The error code.</p>"""
    message: NotRequired[
        "capo_iotsitewise.types.monitor_error_message.MonitorErrorMessage"
    ]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MonitorErrorDetails:
    out: MonitorErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_iotsitewise.types.monitor_error_code

        out["code"] = capo_iotsitewise.types.monitor_error_code._deserialize_json(
            data["code"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
