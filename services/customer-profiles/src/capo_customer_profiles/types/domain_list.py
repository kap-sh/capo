"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_domain_item

DomainList: TypeAlias = list[
    "capo_customer_profiles.types.list_domain_item.ListDomainItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainList:
    import capo_customer_profiles.types.list_domain_item

    out: DomainList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_domain_item._deserialize_json(item)
        )
    return out
