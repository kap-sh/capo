"""Generated from Smithy shape ``com.amazonaws.workspaces#BundleResourceAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.bundle_resource_association

BundleResourceAssociationList: TypeAlias = list[
    "capo_workspaces.types.bundle_resource_association.BundleResourceAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BundleResourceAssociationList:
    import capo_workspaces.types.bundle_resource_association

    out: BundleResourceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.bundle_resource_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BundleResourceAssociationList:
    import capo_workspaces.types.bundle_resource_association

    out: BundleResourceAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.bundle_resource_association._deserialize_cbor(item)
        )
    return out
