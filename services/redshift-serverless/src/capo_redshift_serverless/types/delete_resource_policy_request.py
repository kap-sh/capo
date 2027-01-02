"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteResourcePolicyRequest``."""

from typing_extensions import TypedDict


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the policy to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteResourcePolicyRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
