"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#IndexPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.index_source
    import capo_cloudwatch_logs.types.log_group_identifier
    import capo_cloudwatch_logs.types.policy_document
    import capo_cloudwatch_logs.types.policy_name
    import capo_cloudwatch_logs.types.timestamp


class IndexPolicy(TypedDict, closed=True):
    log_group_identifier: NotRequired[
        "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
    ]
    """<p>The ARN of the log group that this index policy applies to.</p>"""
    last_update_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The date and time that this index policy was most recently updated.</p>"""
    policy_document: NotRequired[
        "capo_cloudwatch_logs.types.policy_document.PolicyDocument"
    ]
    """<p>The policy document for this index policy, in JSON format.</p>"""
    policy_name: NotRequired["capo_cloudwatch_logs.types.policy_name.PolicyName"]
    """<p>The name of this policy. Responses about log group-level field index policies don't have this field, because those policies don't have names.</p>"""
    source: NotRequired["capo_cloudwatch_logs.types.index_source.IndexSource"]
    """<p>This field indicates whether this is an account-level index policy or an index policy that applies only to a single log group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IndexPolicy:
    out: IndexPolicy = {}  # type: ignore[typeddict-item]
    if data.get("logGroupIdentifier") is not None:
        out["log_group_identifier"] = data["logGroupIdentifier"]
    if data.get("lastUpdateTime") is not None:
        out["last_update_time"] = data["lastUpdateTime"]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("source") is not None:
        import capo_cloudwatch_logs.types.index_source

        out["source"] = (
            capo_cloudwatch_logs.types.index_source._deserialize_aws_json_1_1(
                data["source"]
            )
        )
    return out
