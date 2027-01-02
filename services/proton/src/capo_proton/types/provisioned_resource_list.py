"""Generated from Smithy shape ``com.amazonaws.proton#ProvisionedResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.provisioned_resource

ProvisionedResourceList: TypeAlias = list[
    "capo_proton.types.provisioned_resource.ProvisionedResource"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProvisionedResourceList:
    import capo_proton.types.provisioned_resource

    out: ProvisionedResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.provisioned_resource._deserialize_aws_json_1_0(item)
        )
    return out
