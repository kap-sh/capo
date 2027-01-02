"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfDomainName``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.domain_name

ListOfDomainName: TypeAlias = list["capo_api_gateway.types.domain_name.DomainName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDomainName:
    import capo_api_gateway.types.domain_name

    out: ListOfDomainName = []
    for item in data:
        if item is None:
            continue
        out.append(capo_api_gateway.types.domain_name._deserialize_json(item))
    return out
