"""Generated from Smithy shape ``com.amazonaws.mediatailor#Scte35Markers``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.program_start_end_markers


class Scte35Markers(TypedDict, closed=True):
    program_start_end_markers: NotRequired[
        "capo_mediatailor.types.program_start_end_markers.ProgramStartEndMarkers"
    ]
    """<p>The configuration for program start and end boundary markers. When specified, Channel Assembly emits SCTE-35 segmentation descriptors with a <code>segmentation_type_id</code> of <code>0x10</code> (program start) and <code>0x11</code> (program end) at the content boundaries.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Scte35Markers) -> dict:
    out: dict = {}
    if "program_start_end_markers" in value:
        import capo_mediatailor.types.program_start_end_markers

        out["ProgramStartEndMarkers"] = (
            capo_mediatailor.types.program_start_end_markers._serialize_json(
                value["program_start_end_markers"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Scte35Markers:
    out: Scte35Markers = {}  # type: ignore[typeddict-item]
    if data.get("ProgramStartEndMarkers") is not None:
        import capo_mediatailor.types.program_start_end_markers

        out["program_start_end_markers"] = (
            capo_mediatailor.types.program_start_end_markers._deserialize_json(
                data["ProgramStartEndMarkers"]
            )
        )
    return out
