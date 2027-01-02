"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ServiceActionAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.service_action_association

ServiceActionAssociations: TypeAlias = list[
    "capo_service_catalog.types.service_action_association.ServiceActionAssociation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceActionAssociations) -> list:
    import capo_service_catalog.types.service_action_association

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.service_action_association._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceActionAssociations) -> list:
    import capo_service_catalog.types.service_action_association

    out: list = []
    for item in value:
        out.append(
            capo_service_catalog.types.service_action_association._serialize_cbor(item)
        )
    return out
