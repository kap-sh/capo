"""Generated from Smithy shape ``com.amazonaws.firehose#DestinationTableConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.destination_table_configuration

DestinationTableConfigurationList: TypeAlias = list[
    "capo_firehose.types.destination_table_configuration.DestinationTableConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DestinationTableConfigurationList) -> list:
    import capo_firehose.types.destination_table_configuration

    out: list = []
    for item in value:
        out.append(
            capo_firehose.types.destination_table_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DestinationTableConfigurationList:
    import capo_firehose.types.destination_table_configuration

    out: DestinationTableConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_firehose.types.destination_table_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
