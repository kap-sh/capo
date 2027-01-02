"""Generated from Smithy shape ``com.amazonaws.m2#AlternateKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.alternate_key

AlternateKeyList: TypeAlias = list["capo_m2.types.alternate_key.AlternateKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: AlternateKeyList) -> list:
    import capo_m2.types.alternate_key

    out: list = []
    for item in value:
        out.append(capo_m2.types.alternate_key._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AlternateKeyList:
    import capo_m2.types.alternate_key

    out: AlternateKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.alternate_key._deserialize_json(item))
    return out
