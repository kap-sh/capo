"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#LifecyclePolicyStats``."""

from typing_extensions import NotRequired, TypedDict


class LifecyclePolicyStats(TypedDict, closed=True):
    retention_policy_count: NotRequired["int"]
    """<p>The number of retention lifecycle policies in the current account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> LifecyclePolicyStats:
    out: LifecyclePolicyStats = {}  # type: ignore[typeddict-item]
    if data.get("RetentionPolicyCount") is not None:
        out["retention_policy_count"] = data["RetentionPolicyCount"]
    return out
