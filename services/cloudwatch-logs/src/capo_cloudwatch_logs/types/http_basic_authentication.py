"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#HttpBasicAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.http_basic_username
    import capo_cloudwatch_logs.types.secret_arn


class HttpBasicAuthentication(TypedDict, closed=True):
    username: "capo_cloudwatch_logs.types.http_basic_username.HttpBasicUsername"
    """<p>The user name for HTTP basic authentication. The user name can't contain a colon (<code>:</code>).</p>"""
    secret_arn: "capo_cloudwatch_logs.types.secret_arn.SecretArn"
    """<p>The ARN of the Secrets Manager secret whose value is the password.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HttpBasicAuthentication) -> dict:
    out: dict = {}
    out["username"] = value["username"]
    out["secretArn"] = value["secret_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> HttpBasicAuthentication:
    out: HttpBasicAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("username") is not None:
        out["username"] = data["username"]
    else:
        out["username"] = ""
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    else:
        out["secret_arn"] = ""
    return out
