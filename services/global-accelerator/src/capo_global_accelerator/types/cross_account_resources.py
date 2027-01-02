"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CrossAccountResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.cross_account_resource

CrossAccountResources: TypeAlias = list[
    "capo_global_accelerator.types.cross_account_resource.CrossAccountResource"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CrossAccountResources:
    import capo_global_accelerator.types.cross_account_resource

    out: CrossAccountResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.cross_account_resource._deserialize_aws_json_1_1(
                item
            )
        )
    return out
