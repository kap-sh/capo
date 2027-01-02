"""Generated from Smithy shape ``com.amazonaws.mediaconvert#AccelerationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.acceleration_mode


class AccelerationSettings(TypedDict, closed=True):
    mode: NotRequired["capo_mediaconvert.types.acceleration_mode.AccelerationMode"]
    """Specify the conditions when the service will run your job with accelerated transcoding."""


# --- restJson1 ser/de ---
def _serialize_json(value: AccelerationSettings) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_mediaconvert.types.acceleration_mode

        out["mode"] = capo_mediaconvert.types.acceleration_mode._serialize_json(
            value["mode"]
        )
    return out


def _deserialize_json(data: dict) -> AccelerationSettings:
    out: AccelerationSettings = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        import capo_mediaconvert.types.acceleration_mode

        out["mode"] = capo_mediaconvert.types.acceleration_mode._deserialize_json(
            data["mode"]
        )
    return out
