"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.filter_group

GroupList: TypeAlias = list["capo_customer_profiles.types.filter_group.FilterGroup"]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupList) -> list:
    import capo_customer_profiles.types.filter_group

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.filter_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> GroupList:
    import capo_customer_profiles.types.filter_group

    out: GroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.filter_group._deserialize_json(item))
    return out
