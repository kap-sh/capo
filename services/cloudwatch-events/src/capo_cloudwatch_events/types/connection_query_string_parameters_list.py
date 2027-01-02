"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ConnectionQueryStringParametersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_query_string_parameter

ConnectionQueryStringParametersList: TypeAlias = list[
    "capo_cloudwatch_events.types.connection_query_string_parameter.ConnectionQueryStringParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectionQueryStringParametersList) -> list:
    import capo_cloudwatch_events.types.connection_query_string_parameter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_events.types.connection_query_string_parameter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConnectionQueryStringParametersList:
    import capo_cloudwatch_events.types.connection_query_string_parameter

    out: ConnectionQueryStringParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.connection_query_string_parameter._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: ConnectionQueryStringParametersList) -> list[Any]:
    import capo_cloudwatch_events.types.connection_query_string_parameter

    return [
        capo_cloudwatch_events.types.connection_query_string_parameter._redact_sensitive(
            item
        )
        for item in value
    ]
