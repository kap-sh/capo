"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DomainObjectTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.domain_object_types_list_item

DomainObjectTypesList: TypeAlias = list[
    "capo_customer_profiles.types.domain_object_types_list_item.DomainObjectTypesListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainObjectTypesList:
    import capo_customer_profiles.types.domain_object_types_list_item

    out: DomainObjectTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.domain_object_types_list_item._deserialize_json(
                item
            )
        )
    return out
