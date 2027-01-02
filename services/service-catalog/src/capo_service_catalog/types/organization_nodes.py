"""Generated from Smithy shape ``com.amazonaws.servicecatalog#OrganizationNodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.organization_node

OrganizationNodes: TypeAlias = list[
    "capo_service_catalog.types.organization_node.OrganizationNode"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationNodes:
    import capo_service_catalog.types.organization_node

    out: OrganizationNodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.organization_node._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OrganizationNodes:
    import capo_service_catalog.types.organization_node

    out: OrganizationNodes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.organization_node._deserialize_cbor(item))
    return out
