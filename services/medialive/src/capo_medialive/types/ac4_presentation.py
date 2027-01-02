"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4Presentation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.ac4_bed


class Ac4Presentation(TypedDict, closed=True):
    bed: NotRequired["capo_medialive.types.ac4_bed.Ac4Bed"]
    """The bed (channel program) this presentation selects for playback."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """The presentation name."""


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4Presentation) -> dict:
    out: dict = {}
    if "bed" in value:
        import capo_medialive.types.ac4_bed

        out["bed"] = capo_medialive.types.ac4_bed._serialize_json(value["bed"])
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> Ac4Presentation:
    out: Ac4Presentation = {}  # type: ignore[typeddict-item]
    if data.get("bed") is not None:
        import capo_medialive.types.ac4_bed

        out["bed"] = capo_medialive.types.ac4_bed._deserialize_json(data["bed"])
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
