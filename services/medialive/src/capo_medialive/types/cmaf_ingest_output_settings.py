"""Generated from Smithy shape ``com.amazonaws.medialive#CmafIngestOutputSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__string_max256


class CmafIngestOutputSettings(TypedDict, closed=True):
    name_modifier: NotRequired["capo_medialive.types.__string.__string"]
    """String concatenated to the end of the destination filename. Required for multiple outputs of the same type."""
    switching_set_id: NotRequired["capo_medialive.types.__string_max256.__stringMax256"]
    """Identifies the switching set (alternative encodings of the same content) that this output belongs to. Outputs that share an ID must conform to the CMAF switching set constraints."""


# --- restJson1 ser/de ---
def _serialize_json(value: CmafIngestOutputSettings) -> dict:
    out: dict = {}
    if "name_modifier" in value:
        out["nameModifier"] = value["name_modifier"]
    if "switching_set_id" in value:
        out["switchingSetId"] = value["switching_set_id"]
    return out


def _deserialize_json(data: dict) -> CmafIngestOutputSettings:
    out: CmafIngestOutputSettings = {}  # type: ignore[typeddict-item]
    if data.get("nameModifier") is not None:
        out["name_modifier"] = data["nameModifier"]
    if data.get("switchingSetId") is not None:
        out["switching_set_id"] = data["switchingSetId"]
    return out
