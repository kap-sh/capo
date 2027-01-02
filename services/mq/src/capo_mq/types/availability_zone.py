"""Generated from Smithy shape ``com.amazonaws.mq#AvailabilityZone``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class AvailabilityZone(TypedDict, closed=True):
    name: NotRequired["capo_mq.types.__string.__string"]
    """<p>Id for the availability zone.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AvailabilityZone:
    out: AvailabilityZone = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
