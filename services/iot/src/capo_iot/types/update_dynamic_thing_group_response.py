"""Generated from Smithy shape ``com.amazonaws.iot#UpdateDynamicThingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.version


class UpdateDynamicThingGroupResponse(TypedDict, closed=True):
    version: "capo_iot.types.version.Version"
    """<p>The dynamic thing group version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDynamicThingGroupResponse:
    out: UpdateDynamicThingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    return out
