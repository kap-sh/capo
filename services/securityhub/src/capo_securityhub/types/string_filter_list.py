"""Generated from Smithy shape ``com.amazonaws.securityhub#StringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.string_filter

StringFilterList: TypeAlias = list["capo_securityhub.types.string_filter.StringFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: StringFilterList) -> list:
    import capo_securityhub.types.string_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.string_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StringFilterList:
    import capo_securityhub.types.string_filter

    out: StringFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.string_filter._deserialize_json(item))
    return out
