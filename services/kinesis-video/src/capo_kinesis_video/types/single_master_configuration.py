"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#SingleMasterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.message_ttl_seconds


class SingleMasterConfiguration(TypedDict, closed=True):
    message_ttl_seconds: NotRequired[
        "capo_kinesis_video.types.message_ttl_seconds.MessageTtlSeconds"
    ]
    """<p>The period of time (in seconds) a signaling channel retains undelivered messages before they are discarded. Use to update this value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SingleMasterConfiguration) -> dict:
    out: dict = {}
    if "message_ttl_seconds" in value:
        out["MessageTtlSeconds"] = value["message_ttl_seconds"]
    return out


def _deserialize_json(data: dict) -> SingleMasterConfiguration:
    out: SingleMasterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MessageTtlSeconds") is not None:
        out["message_ttl_seconds"] = data["MessageTtlSeconds"]
    return out
