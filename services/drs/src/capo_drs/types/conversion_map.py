"""Generated from Smithy shape ``com.amazonaws.drs#ConversionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.ebs_snapshot

ConversionMap: TypeAlias = dict[
    "capo_drs.types.ebs_snapshot.EbsSnapshot", "capo_drs.types.ebs_snapshot.EbsSnapshot"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConversionMap:
    out: ConversionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
