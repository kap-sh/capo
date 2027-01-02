"""Generated from Smithy shape ``com.amazonaws.lightsail#LogEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.string


class LogEvent(TypedDict, closed=True):
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the database log event was created.</p>"""
    message: NotRequired["capo_lightsail.types.string.string"]
    """<p>The message of the database log event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LogEvent:
    out: LogEvent = {}  # type: ignore[typeddict-item]
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
