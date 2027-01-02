"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DistributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.distribution

DistributionList: TypeAlias = list["capo_imagebuilder.types.distribution.Distribution"]


# --- restJson1 ser/de ---
def _serialize_json(value: DistributionList) -> list:
    import capo_imagebuilder.types.distribution

    out: list = []
    for item in value:
        out.append(capo_imagebuilder.types.distribution._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DistributionList:
    import capo_imagebuilder.types.distribution

    out: DistributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_imagebuilder.types.distribution._deserialize_json(item))
    return out
