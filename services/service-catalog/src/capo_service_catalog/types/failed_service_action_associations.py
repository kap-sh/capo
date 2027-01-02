"""Generated from Smithy shape ``com.amazonaws.servicecatalog#FailedServiceActionAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.failed_service_action_association

FailedServiceActionAssociations: TypeAlias = list[
    "capo_service_catalog.types.failed_service_action_association.FailedServiceActionAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedServiceActionAssociations:
    import capo_service_catalog.types.failed_service_action_association

    out: FailedServiceActionAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.failed_service_action_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FailedServiceActionAssociations:
    import capo_service_catalog.types.failed_service_action_association

    out: FailedServiceActionAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.failed_service_action_association._deserialize_cbor(
                item
            )
        )
    return out
