"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DvbSubSourceSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min1_max2147483647


class DvbSubSourceSettings(TypedDict, closed=True):
    pid: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max2147483647.__integerMin1Max2147483647"
    ]
    """When using DVB-Sub with Burn-in, use this PID for the source content. Unused for DVB-Sub passthrough. All DVB-Sub content is passed through, regardless of selectors."""


# --- restJson1 ser/de ---
def _serialize_json(value: DvbSubSourceSettings) -> dict:
    out: dict = {}
    if "pid" in value:
        out["pid"] = value["pid"]
    return out


def _deserialize_json(data: dict) -> DvbSubSourceSettings:
    out: DvbSubSourceSettings = {}  # type: ignore[typeddict-item]
    if data.get("pid") is not None:
        out["pid"] = data["pid"]
    return out
