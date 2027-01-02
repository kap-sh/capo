"""Generated from Smithy shape ``com.amazonaws.apigateway#ListOfDomainNameAccessAssociation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_api_gateway.types.domain_name_access_association

ListOfDomainNameAccessAssociation: TypeAlias = list[
    "capo_api_gateway.types.domain_name_access_association.DomainNameAccessAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfDomainNameAccessAssociation:
    import capo_api_gateway.types.domain_name_access_association

    out: ListOfDomainNameAccessAssociation = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_api_gateway.types.domain_name_access_association._deserialize_json(
                item
            )
        )
    return out
