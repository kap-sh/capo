"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfColorCorrection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.color_correction

__listOfColorCorrection: TypeAlias = list[
    "capo_medialive.types.color_correction.ColorCorrection"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfColorCorrection) -> list:
    import capo_medialive.types.color_correction

    out: list = []
    for item in value:
        out.append(capo_medialive.types.color_correction._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfColorCorrection:
    import capo_medialive.types.color_correction

    out: __listOfColorCorrection = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.color_correction._deserialize_json(item))
    return out
