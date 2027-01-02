"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfKeyValuePair``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.key_value_pair

__listOfKeyValuePair: TypeAlias = list["capo_macie2.types.key_value_pair.KeyValuePair"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfKeyValuePair:
    import capo_macie2.types.key_value_pair

    out: __listOfKeyValuePair = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.key_value_pair._deserialize_json(item))
    return out
