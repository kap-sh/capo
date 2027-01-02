"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ConnectionHeaderParametersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_header_parameter

ConnectionHeaderParametersList: TypeAlias = list[
    "capo_cloudwatch_events.types.connection_header_parameter.ConnectionHeaderParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionHeaderParametersList) -> list:
    import capo_cloudwatch_events.types.connection_header_parameter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.connection_header_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConnectionHeaderParametersList:
    import capo_cloudwatch_events.types.connection_header_parameter

    out: ConnectionHeaderParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.connection_header_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: ConnectionHeaderParametersList) -> list[Any]:
    import capo_cloudwatch_events.types.connection_header_parameter

    return [
        capo_cloudwatch_events.types.connection_header_parameter._redact_sensitive(item)
        for item in value
    ]
