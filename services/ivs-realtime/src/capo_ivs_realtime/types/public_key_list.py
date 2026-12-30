"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#PublicKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.public_key_summary

PublicKeyList: TypeAlias = list[
    "capo_ivs_realtime.types.public_key_summary.PublicKeySummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PublicKeyList:
    import capo_ivs_realtime.types.public_key_summary

    out: PublicKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs_realtime.types.public_key_summary.deserialize_json(item))
    return out
