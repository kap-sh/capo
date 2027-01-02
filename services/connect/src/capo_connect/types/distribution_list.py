"""Generated from Smithy shape ``com.amazonaws.connect#DistributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.distribution

DistributionList: TypeAlias = list["capo_connect.types.distribution.Distribution"]


# --- restJson1 ser/de ---
def _serialize_json(value: DistributionList) -> list:
    import capo_connect.types.distribution

    out: list = []
    for item in value:
        out.append(capo_connect.types.distribution._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DistributionList:
    import capo_connect.types.distribution

    out: DistributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.distribution._deserialize_json(item))
    return out
