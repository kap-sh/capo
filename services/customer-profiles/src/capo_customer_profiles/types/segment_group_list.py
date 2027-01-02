"""Generated from Smithy shape ``com.amazonaws.customerprofiles#SegmentGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.group

SegmentGroupList: TypeAlias = list["capo_customer_profiles.types.group.Group"]


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentGroupList) -> list:
    import capo_customer_profiles.types.group

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SegmentGroupList:
    import capo_customer_profiles.types.group

    out: SegmentGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.group._deserialize_json(item))
    return out


def _redact_sensitive(value: SegmentGroupList) -> list[Any]:
    import capo_customer_profiles.types.group

    return [
        capo_customer_profiles.types.group._redact_sensitive(item) for item in value
    ]
