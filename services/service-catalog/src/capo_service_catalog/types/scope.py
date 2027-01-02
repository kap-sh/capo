"""Generated from Smithy shape ``com.amazonaws.servicecatalog#Scope``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.resource_attribute

Scope: TypeAlias = list[
    "capo_service_catalog.types.resource_attribute.ResourceAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Scope:
    import capo_service_catalog.types.resource_attribute

    out: Scope = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.resource_attribute._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Scope:
    import capo_service_catalog.types.resource_attribute

    out: Scope = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.resource_attribute._deserialize_cbor(item)
        )
    return out
