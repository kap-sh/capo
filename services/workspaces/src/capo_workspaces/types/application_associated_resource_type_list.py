"""Generated from Smithy shape ``com.amazonaws.workspaces#ApplicationAssociatedResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.application_associated_resource_type

ApplicationAssociatedResourceTypeList: TypeAlias = list[
    "capo_workspaces.types.application_associated_resource_type.ApplicationAssociatedResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationAssociatedResourceTypeList) -> list:
    import capo_workspaces.types.application_associated_resource_type

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.application_associated_resource_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApplicationAssociatedResourceTypeList) -> list:
    import capo_workspaces.types.application_associated_resource_type

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.application_associated_resource_type._serialize_cbor(
                item
            )
        )
    return out
