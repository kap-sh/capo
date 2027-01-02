"""Generated from Smithy shape ``com.amazonaws.customerprofiles#MatchesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.match_item

MatchesList: TypeAlias = list["capo_customer_profiles.types.match_item.MatchItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchesList:
    import capo_customer_profiles.types.match_item

    out: MatchesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.match_item._deserialize_json(item))
    return out
