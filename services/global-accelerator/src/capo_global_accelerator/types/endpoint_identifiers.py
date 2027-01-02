"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#EndpointIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_identifier

EndpointIdentifiers: TypeAlias = list[
    "capo_global_accelerator.types.endpoint_identifier.EndpointIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointIdentifiers) -> list:
    import capo_global_accelerator.types.endpoint_identifier

    out: list = []
    for item in value:
        out.append(
            capo_global_accelerator.types.endpoint_identifier._serialize_aws_json_1_1(
                item
            )
        )
    return out
