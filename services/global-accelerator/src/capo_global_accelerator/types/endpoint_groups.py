"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#EndpointGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_group

EndpointGroups: TypeAlias = list[
    "capo_global_accelerator.types.endpoint_group.EndpointGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointGroups:
    import capo_global_accelerator.types.endpoint_group

    out: EndpointGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.endpoint_group._deserialize_aws_json_1_1(item)
        )
    return out
