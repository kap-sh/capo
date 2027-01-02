"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#PredicateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.predicate

PredicateList: TypeAlias = list["capo_amplifyuibuilder.types.predicate.Predicate"]


# --- restJson1 ser/de ---
def _serialize_json(value: PredicateList) -> list:
    import capo_amplifyuibuilder.types.predicate

    out: list = []
    for item in value:
        out.append(capo_amplifyuibuilder.types.predicate._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PredicateList:
    import capo_amplifyuibuilder.types.predicate

    out: PredicateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.predicate._deserialize_json(item))
    return out
