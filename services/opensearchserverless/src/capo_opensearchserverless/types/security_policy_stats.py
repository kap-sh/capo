"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityPolicyStats``."""

from typing_extensions import NotRequired, TypedDict


class SecurityPolicyStats(TypedDict, closed=True):
    encryption_policy_count: NotRequired["int"]
    """<p>The number of encryption policies in the current account.</p>"""
    network_policy_count: NotRequired["int"]
    """<p>The number of network policies in the current account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SecurityPolicyStats:
    out: SecurityPolicyStats = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionPolicyCount") is not None:
        out["encryption_policy_count"] = data["EncryptionPolicyCount"]
    if data.get("NetworkPolicyCount") is not None:
        out["network_policy_count"] = data["NetworkPolicyCount"]
    return out
