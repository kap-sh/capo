"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#HttpHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.http_header_name
    import capo_cloudwatch_logs.types.http_header_value

HttpHeaders: TypeAlias = dict[
    "capo_cloudwatch_logs.types.http_header_name.HttpHeaderName",
    "capo_cloudwatch_logs.types.http_header_value.HttpHeaderValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: HttpHeaders) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> HttpHeaders:
    out: HttpHeaders = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
