"""Generated from Smithy shape ``com.amazonaws.entityresolution#MatchGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.match_group

MatchGroupsList: TypeAlias = list["capo_entityresolution.types.match_group.MatchGroup"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchGroupsList:
    import capo_entityresolution.types.match_group

    out: MatchGroupsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.match_group._deserialize_json(item))
    return out
