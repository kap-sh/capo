"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#EndpointDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_description

EndpointDescriptions: TypeAlias = list[
    "capo_global_accelerator.types.endpoint_description.EndpointDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointDescriptions:
    import capo_global_accelerator.types.endpoint_description

    out: EndpointDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.endpoint_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
