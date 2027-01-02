"""Generated from Smithy shape ``com.amazonaws.securityhub#NumberFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.number_filter

NumberFilterList: TypeAlias = list["capo_securityhub.types.number_filter.NumberFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: NumberFilterList) -> list:
    import capo_securityhub.types.number_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.number_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> NumberFilterList:
    import capo_securityhub.types.number_filter

    out: NumberFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.number_filter._deserialize_json(item))
    return out
