"""Generated from Smithy shape ``com.amazonaws.iot#UpdateThingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.version


class UpdateThingGroupResponse(TypedDict, closed=True):
    version: "capo_iot.types.version.Version"
    """<p>The version of the updated thing group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateThingGroupResponse:
    out: UpdateThingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    return out
