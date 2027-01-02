"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#StructuredMessageDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair

StructuredMessageDefinition: TypeAlias = list[
    "capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair.StructuredMessageFieldNameAndDataTypePair"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StructuredMessageDefinition) -> list:
    import capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> StructuredMessageDefinition:
    import capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair

    out: StructuredMessageDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.structured_message_field_name_and_data_type_pair._deserialize_aws_json_1_0(
                item
            )
        )
    return out
