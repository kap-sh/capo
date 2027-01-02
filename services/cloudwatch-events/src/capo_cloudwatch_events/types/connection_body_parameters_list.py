"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ConnectionBodyParametersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_body_parameter

ConnectionBodyParametersList: TypeAlias = list[
    "capo_cloudwatch_events.types.connection_body_parameter.ConnectionBodyParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionBodyParametersList) -> list:
    import capo_cloudwatch_events.types.connection_body_parameter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.connection_body_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConnectionBodyParametersList:
    import capo_cloudwatch_events.types.connection_body_parameter

    out: ConnectionBodyParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.connection_body_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: ConnectionBodyParametersList) -> list[Any]:
    import capo_cloudwatch_events.types.connection_body_parameter

    return [
        capo_cloudwatch_events.types.connection_body_parameter._redact_sensitive(item)
        for item in value
    ]
