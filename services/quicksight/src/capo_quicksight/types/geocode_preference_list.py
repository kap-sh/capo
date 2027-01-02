"""Generated from Smithy shape ``com.amazonaws.quicksight#GeocodePreferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.geocode_preference

GeocodePreferenceList: TypeAlias = list[
    "capo_quicksight.types.geocode_preference.GeocodePreference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodePreferenceList) -> list:
    import capo_quicksight.types.geocode_preference

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.geocode_preference._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GeocodePreferenceList:
    import capo_quicksight.types.geocode_preference

    out: GeocodePreferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.geocode_preference._deserialize_json(item))
    return out
