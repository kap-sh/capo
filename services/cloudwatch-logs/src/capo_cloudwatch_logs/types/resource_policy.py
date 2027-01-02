"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ResourcePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.expected_revision_id
    import capo_cloudwatch_logs.types.policy_document
    import capo_cloudwatch_logs.types.policy_name
    import capo_cloudwatch_logs.types.policy_scope
    import capo_cloudwatch_logs.types.timestamp


class ResourcePolicy(TypedDict, closed=True):
    policy_name: NotRequired["capo_cloudwatch_logs.types.policy_name.PolicyName"]
    """<p>The name of the resource policy.</p>"""
    policy_document: NotRequired[
        "capo_cloudwatch_logs.types.policy_document.PolicyDocument"
    ]
    """<p>The details of the policy.</p>"""
    last_updated_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>Timestamp showing when this policy was last updated, expressed as the number of milliseconds after <code>Jan 1, 1970 00:00:00 UTC</code>.</p>"""
    policy_scope: NotRequired["capo_cloudwatch_logs.types.policy_scope.PolicyScope"]
    """<p>Specifies scope of the resource policy. Valid values are ACCOUNT or RESOURCE.</p>"""
    resource_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the CloudWatch Logs resource to which the resource policy is attached. Only populated for resource-scoped policies.</p>"""
    revision_id: NotRequired[
        "capo_cloudwatch_logs.types.expected_revision_id.ExpectedRevisionId"
    ]
    """<p>The revision ID of the resource policy. Only populated for resource-scoped policies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourcePolicy:
    out: ResourcePolicy = {}  # type: ignore[typeddict-item]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("policyScope") is not None:
        import capo_cloudwatch_logs.types.policy_scope

        out["policy_scope"] = (
            capo_cloudwatch_logs.types.policy_scope._deserialize_aws_json_1_1(
                data["policyScope"]
            )
        )
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    return out
