"""Generated from Smithy shape ``com.amazonaws.mediaconvert#NielsenConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min0_max0
    import capo_mediaconvert.types.__string


class NielsenConfiguration(TypedDict, closed=True):
    breakout_code: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max0.__integerMin0Max0"
    ]
    """Nielsen has discontinued the use of breakout code functionality. If you must include this property, set the value to zero."""
    distributor_id: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Use Distributor ID to specify the distributor ID that is assigned to your organization by Nielsen."""


# --- restJson1 ser/de ---
def _serialize_json(value: NielsenConfiguration) -> dict:
    out: dict = {}
    if "breakout_code" in value:
        out["breakoutCode"] = value["breakout_code"]
    if "distributor_id" in value:
        out["distributorId"] = value["distributor_id"]
    return out


def _deserialize_json(data: dict) -> NielsenConfiguration:
    out: NielsenConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("breakoutCode") is not None:
        out["breakout_code"] = data["breakoutCode"]
    if data.get("distributorId") is not None:
        out["distributor_id"] = data["distributorId"]
    return out
