"""Generated from Smithy shape ``com.amazonaws.glue#ConnectorPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.connector_property

ConnectorPropertyList: TypeAlias = list[
    "capo_glue.types.connector_property.ConnectorProperty"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectorPropertyList) -> list:
    import capo_glue.types.connector_property

    out: list = []
    for item in value:
        out.append(capo_glue.types.connector_property._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ConnectorPropertyList:
    import capo_glue.types.connector_property

    out: ConnectorPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.connector_property._deserialize_aws_json_1_1(item))
    return out
