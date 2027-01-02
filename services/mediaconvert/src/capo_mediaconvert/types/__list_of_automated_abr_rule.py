"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfAutomatedAbrRule``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.automated_abr_rule

__listOfAutomatedAbrRule: TypeAlias = list[
    "capo_mediaconvert.types.automated_abr_rule.AutomatedAbrRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAutomatedAbrRule) -> list:
    import capo_mediaconvert.types.automated_abr_rule

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.automated_abr_rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAutomatedAbrRule:
    import capo_mediaconvert.types.automated_abr_rule

    out: __listOfAutomatedAbrRule = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.automated_abr_rule._deserialize_json(item))
    return out
