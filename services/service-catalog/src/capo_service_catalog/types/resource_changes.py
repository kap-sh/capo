"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ResourceChanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.resource_change

ResourceChanges: TypeAlias = list[
    "capo_service_catalog.types.resource_change.ResourceChange"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceChanges:
    import capo_service_catalog.types.resource_change

    out: ResourceChanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.resource_change._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceChanges:
    import capo_service_catalog.types.resource_change

    out: ResourceChanges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.resource_change._deserialize_cbor(item))
    return out
