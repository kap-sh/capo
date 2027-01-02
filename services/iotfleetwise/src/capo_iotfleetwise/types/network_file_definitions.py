"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#NetworkFileDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.network_file_definition

NetworkFileDefinitions: TypeAlias = list[
    "capo_iotfleetwise.types.network_file_definition.NetworkFileDefinition"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NetworkFileDefinitions) -> list:
    import capo_iotfleetwise.types.network_file_definition

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.network_file_definition._serialize_aws_json_1_0(
                item
            )
        )
    return out
