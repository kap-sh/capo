"""Generated from Smithy shape ``com.amazonaws.mediaconvert#F4vSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.f4v_moov_placement


class F4vSettings(TypedDict, closed=True):
    moov_placement: NotRequired[
        "capo_mediaconvert.types.f4v_moov_placement.F4vMoovPlacement"
    ]
    """To place the MOOV atom at the beginning of your output, which is useful for progressive downloading: Leave blank or choose Progressive download. To place the MOOV at the end of your output: Choose Normal."""


# --- restJson1 ser/de ---
def _serialize_json(value: F4vSettings) -> dict:
    out: dict = {}
    if "moov_placement" in value:
        import capo_mediaconvert.types.f4v_moov_placement

        out["moovPlacement"] = (
            capo_mediaconvert.types.f4v_moov_placement._serialize_json(
                value["moov_placement"]
            )
        )
    return out


def _deserialize_json(data: dict) -> F4vSettings:
    out: F4vSettings = {}  # type: ignore[typeddict-item]
    if data.get("moovPlacement") is not None:
        import capo_mediaconvert.types.f4v_moov_placement

        out["moov_placement"] = (
            capo_mediaconvert.types.f4v_moov_placement._deserialize_json(
                data["moovPlacement"]
            )
        )
    return out
