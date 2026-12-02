"""Generated from Smithy shape ``com.amazonaws.apiportal#FailedManagedApiItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.failed_managed_api_item

FailedManagedApiItemList: TypeAlias = list[
    "capo_apiportal.types.failed_managed_api_item.FailedManagedApiItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: FailedManagedApiItemList) -> list:
    import capo_apiportal.types.failed_managed_api_item

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.failed_managed_api_item.serialize_json(item))
    return out


def deserialize_json(data: list) -> FailedManagedApiItemList:
    import capo_apiportal.types.failed_managed_api_item

    out: FailedManagedApiItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.failed_managed_api_item.deserialize_json(item))
    return out
