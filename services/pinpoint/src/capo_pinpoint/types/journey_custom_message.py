"""Generated from Smithy shape ``com.amazonaws.pinpoint#JourneyCustomMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class JourneyCustomMessage(TypedDict, closed=True):
    data: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The message content that's passed to an AWS Lambda function or to a web hook.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JourneyCustomMessage) -> dict:
    out: dict = {}
    if "data" in value:
        out["Data"] = value["data"]
    return out


def _deserialize_json(data: dict) -> JourneyCustomMessage:
    out: JourneyCustomMessage = {}  # type: ignore[typeddict-item]
    if data.get("Data") is not None:
        out["data"] = data["Data"]
    return out
