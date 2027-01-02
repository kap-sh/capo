"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#DataDestinationConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.data_destination_config

DataDestinationConfigs: TypeAlias = list[
    "capo_iotfleetwise.types.data_destination_config.DataDestinationConfig"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DataDestinationConfigs) -> list:
    import capo_iotfleetwise.types.data_destination_config

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.data_destination_config._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> DataDestinationConfigs:
    import capo_iotfleetwise.types.data_destination_config

    out: DataDestinationConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.data_destination_config._deserialize_aws_json_1_0(
                item
            )
        )
    return out
