"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#BearerTokenAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.secret_arn


class BearerTokenAuthentication(TypedDict, closed=True):
    secret_arn: "capo_cloudwatch_logs.types.secret_arn.SecretArn"
    """<p>The ARN of the Secrets Manager secret whose value is the bearer token.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BearerTokenAuthentication) -> dict:
    out: dict = {}
    out["secretArn"] = value["secret_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> BearerTokenAuthentication:
    out: BearerTokenAuthentication = {}  # type: ignore[typeddict-item]
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    else:
        out["secret_arn"] = ""
    return out
