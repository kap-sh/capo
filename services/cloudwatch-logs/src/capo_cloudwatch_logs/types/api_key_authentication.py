"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ApiKeyAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.http_header_name
    import capo_cloudwatch_logs.types.secret_arn


class ApiKeyAuthentication(TypedDict, closed=True):
    header_name: "capo_cloudwatch_logs.types.http_header_name.HttpHeaderName"
    """<p>The name of the HTTP header that carries the API key. The name can't start with <code>x-amz-</code> or <code>proxy-</code>.</p>"""
    secret_arn: "capo_cloudwatch_logs.types.secret_arn.SecretArn"
    """<p>The ARN of the Secrets Manager secret whose value is the API key, exactly as the endpoint expects it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApiKeyAuthentication) -> dict:
    out: dict = {}
    out["headerName"] = value["header_name"]
    out["secretArn"] = value["secret_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ApiKeyAuthentication:
    out: ApiKeyAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("headerName") is not None:
        out["header_name"] = data["headerName"]
    else:
        out["header_name"] = ""
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    else:
        out["secret_arn"] = ""
    return out
