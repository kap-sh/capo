"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexSettingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1000000_max100000000


class MultiplexSettingsSummary(TypedDict, closed=True):
    transport_stream_bitrate: NotRequired[
        "capo_medialive.types.__integer_min1000000_max100000000.__integerMin1000000Max100000000"
    ]
    """Transport stream bit rate."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MultiplexSettingsSummary:
    out: MultiplexSettingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("transportStreamBitrate") is not None:
        out["transport_stream_bitrate"] = data["transportStreamBitrate"]
    return out
