"""Generated from Smithy shape ``com.amazonaws.geoplaces#SecondaryAddressComponentMatchScoreList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.secondary_address_component_match_score

SecondaryAddressComponentMatchScoreList: TypeAlias = list[
    "capo_geo_places.types.secondary_address_component_match_score.SecondaryAddressComponentMatchScore"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SecondaryAddressComponentMatchScoreList:
    import capo_geo_places.types.secondary_address_component_match_score

    out: SecondaryAddressComponentMatchScoreList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_places.types.secondary_address_component_match_score._deserialize_json(
                item
            )
        )
    return out
