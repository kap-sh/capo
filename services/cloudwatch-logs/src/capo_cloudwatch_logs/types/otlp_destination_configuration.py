"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OtlpDestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.http_authentication
    import capo_cloudwatch_logs.types.http_endpoint_url
    import capo_cloudwatch_logs.types.http_headers
    import capo_cloudwatch_logs.types.http_max_payload_size_in_bytes


class OtlpDestinationConfiguration(TypedDict, closed=True):
    endpoint: NotRequired[
        "capo_cloudwatch_logs.types.http_endpoint_url.HttpEndpointUrl"
    ]
    """<p>The base HTTPS URL of the OTLP endpoint. CloudWatch Logs appends <code>/v1/logs</code> for logs and <code>/v1/traces</code> for traces. If you also specify <code>logsEndpoint</code> or <code>tracesEndpoint</code>, that URL is used for its signal instead.</p>"""
    logs_endpoint: NotRequired[
        "capo_cloudwatch_logs.types.http_endpoint_url.HttpEndpointUrl"
    ]
    """<p>The full HTTPS URL to send logs to. CloudWatch Logs uses this URL exactly as given. If you specify both <code>endpoint</code> and <code>logsEndpoint</code>, logs are sent to <code>logsEndpoint</code>.</p>"""
    traces_endpoint: NotRequired[
        "capo_cloudwatch_logs.types.http_endpoint_url.HttpEndpointUrl"
    ]
    """<p>The full HTTPS URL to send traces to. CloudWatch Logs uses this URL exactly as given. If you specify both <code>endpoint</code> and <code>tracesEndpoint</code>, traces are sent to <code>tracesEndpoint</code>.</p>"""
    max_payload_size_in_bytes: NotRequired[
        "capo_cloudwatch_logs.types.http_max_payload_size_in_bytes.HttpMaxPayloadSizeInBytes"
    ]
    """<p>The maximum uncompressed size, in bytes, of the body of one request to the endpoint. Valid values are from 65,536 to 4,194,304. The default is 1,048,576.</p>"""
    headers: NotRequired["capo_cloudwatch_logs.types.http_headers.HttpHeaders"]
    """<p>Up to 20 additional HTTP headers to send with every request, for example vendor-specific settings. Header names can't be standard HTTP header names, can't start with <code>x-amz-</code> or <code>proxy-</code>, and can't be the header that <code>authentication</code> sets. Don't use headers for credentials. Use <code>authentication</code> instead.</p>"""
    authentication: "capo_cloudwatch_logs.types.http_authentication.HttpAuthentication"
    """<p>How CloudWatch Logs authenticates to the endpoint. The credential is stored in Secrets Manager, and the subscription filter stores only the ARN of the secret.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OtlpDestinationConfiguration) -> dict:
    out: dict = {}
    if "endpoint" in value:
        out["endpoint"] = value["endpoint"]
    if "logs_endpoint" in value:
        out["logsEndpoint"] = value["logs_endpoint"]
    if "traces_endpoint" in value:
        out["tracesEndpoint"] = value["traces_endpoint"]
    if "max_payload_size_in_bytes" in value:
        out["maxPayloadSizeInBytes"] = value["max_payload_size_in_bytes"]
    if "headers" in value:
        import capo_cloudwatch_logs.types.http_headers

        out["headers"] = (
            capo_cloudwatch_logs.types.http_headers._serialize_aws_json_1_1(
                value["headers"]
            )
        )
    import capo_cloudwatch_logs.types.http_authentication

    out["authentication"] = (
        capo_cloudwatch_logs.types.http_authentication._serialize_aws_json_1_1(
            value["authentication"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OtlpDestinationConfiguration:
    out: OtlpDestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("logsEndpoint") is not None:
        out["logs_endpoint"] = data["logsEndpoint"]
    if data.get("tracesEndpoint") is not None:
        out["traces_endpoint"] = data["tracesEndpoint"]
    if data.get("maxPayloadSizeInBytes") is not None:
        out["max_payload_size_in_bytes"] = data["maxPayloadSizeInBytes"]
    if data.get("headers") is not None:
        import capo_cloudwatch_logs.types.http_headers

        out["headers"] = (
            capo_cloudwatch_logs.types.http_headers._deserialize_aws_json_1_1(
                data["headers"]
            )
        )
    if data.get("authentication") is not None:
        import capo_cloudwatch_logs.types.http_authentication

        out["authentication"] = (
            capo_cloudwatch_logs.types.http_authentication._deserialize_aws_json_1_1(
                data["authentication"]
            )
        )
    else:
        out["authentication"] = {"$unknown": {"name": ""}}
    return out
