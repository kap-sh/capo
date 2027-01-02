"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#EndpointConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_configuration

EndpointConfigurations: TypeAlias = list[
    "capo_global_accelerator.types.endpoint_configuration.EndpointConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointConfigurations) -> list:
    import capo_global_accelerator.types.endpoint_configuration

    out: list = []
    for item in value:
        out.append(
            capo_global_accelerator.types.endpoint_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out
