"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ResourceChangeDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.resource_change_detail

ResourceChangeDetails: TypeAlias = list[
    "capo_service_catalog.types.resource_change_detail.ResourceChangeDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceChangeDetails:
    import capo_service_catalog.types.resource_change_detail

    out: ResourceChangeDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.resource_change_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResourceChangeDetails:
    import capo_service_catalog.types.resource_change_detail

    out: ResourceChangeDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.resource_change_detail._deserialize_cbor(item)
        )
    return out
