"""Generated from Smithy shape ``com.amazonaws.health#EventDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.event_description2


class EventDescription(TypedDict, closed=True):
    latest_description: NotRequired[
        "capo_health.types.event_description2.EventDescription2"
    ]
    """<p>The most recent description of the event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventDescription:
    out: EventDescription = {}  # type: ignore[typeddict-item]
    if data.get("latestDescription") is not None:
        out["latest_description"] = data["latestDescription"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EventDescription:
    out: EventDescription = {}  # type: ignore[typeddict-item]
    if data.get("latestDescription") is not None:
        out["latest_description"] = data["latestDescription"]
    return out
