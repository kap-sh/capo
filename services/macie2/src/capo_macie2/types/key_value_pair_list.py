"""Generated from Smithy shape ``com.amazonaws.macie2#KeyValuePairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.key_value_pair

KeyValuePairList: TypeAlias = list["capo_macie2.types.key_value_pair.KeyValuePair"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KeyValuePairList:
    import capo_macie2.types.key_value_pair

    out: KeyValuePairList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.key_value_pair._deserialize_json(item))
    return out
