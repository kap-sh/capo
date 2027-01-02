"""Generated from Smithy shape ``com.amazonaws.workspaces#BundleAssociatedResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.bundle_associated_resource_type

BundleAssociatedResourceTypeList: TypeAlias = list[
    "capo_workspaces.types.bundle_associated_resource_type.BundleAssociatedResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BundleAssociatedResourceTypeList) -> list:
    import capo_workspaces.types.bundle_associated_resource_type

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.bundle_associated_resource_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BundleAssociatedResourceTypeList) -> list:
    import capo_workspaces.types.bundle_associated_resource_type

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.bundle_associated_resource_type._serialize_cbor(item)
        )
    return out
