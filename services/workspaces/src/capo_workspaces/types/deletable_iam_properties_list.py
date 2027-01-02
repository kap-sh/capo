"""Generated from Smithy shape ``com.amazonaws.workspaces#DeletableIamPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.deletable_iam_property

DeletableIamPropertiesList: TypeAlias = list[
    "capo_workspaces.types.deletable_iam_property.DeletableIamProperty"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeletableIamPropertiesList) -> list:
    import capo_workspaces.types.deletable_iam_property

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.deletable_iam_property._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletableIamPropertiesList) -> list:
    import capo_workspaces.types.deletable_iam_property

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.deletable_iam_property._serialize_cbor(item))
    return out
