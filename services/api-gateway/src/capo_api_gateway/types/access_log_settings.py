"""Generated from Smithy shape ``com.amazonaws.apigateway#AccessLogSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class AccessLogSettings(TypedDict, closed=True):
    format: NotRequired["capo_api_gateway.types.string.String"]
    """<p>A single line format of the access logs of data, as specified by selected $context variables. The format must include at least <code>$context.requestId</code>.</p>"""
    destination_arn: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch Logs log group or Kinesis Data Firehose delivery stream to receive access logs. If you specify a Kinesis Data Firehose delivery stream, the stream name must begin with <code>amazon-apigateway-</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessLogSettings:
    out: AccessLogSettings = {}  # type: ignore[typeddict-item]
    if data.get("format") is not None:
        out["format"] = data["format"]
    if data.get("destinationArn") is not None:
        out["destination_arn"] = data["destinationArn"]
    return out
