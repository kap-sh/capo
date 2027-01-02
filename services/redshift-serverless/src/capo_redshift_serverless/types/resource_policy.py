"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ResourcePolicy``."""

from typing_extensions import NotRequired, TypedDict


class ResourcePolicy(TypedDict, closed=True):
    resource_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the policy.</p>"""
    policy: NotRequired["str"]
    """<p>The resource policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourcePolicy:
    out: ResourcePolicy = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    return out
