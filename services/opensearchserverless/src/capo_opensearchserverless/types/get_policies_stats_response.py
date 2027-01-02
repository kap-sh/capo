"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#GetPoliciesStatsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.access_policy_stats
    import capo_opensearchserverless.types.lifecycle_policy_stats
    import capo_opensearchserverless.types.security_config_stats
    import capo_opensearchserverless.types.security_policy_stats


class GetPoliciesStatsResponse(TypedDict, closed=True):
    access_policy_stats: NotRequired[
        "capo_opensearchserverless.types.access_policy_stats.AccessPolicyStats"
    ]
    """<p>Information about the data access policies in your account.</p>"""
    security_policy_stats: NotRequired[
        "capo_opensearchserverless.types.security_policy_stats.SecurityPolicyStats"
    ]
    """<p>Information about the security policies in your account.</p>"""
    security_config_stats: NotRequired[
        "capo_opensearchserverless.types.security_config_stats.SecurityConfigStats"
    ]
    """<p>Information about the security configurations in your account.</p>"""
    lifecycle_policy_stats: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_stats.LifecyclePolicyStats"
    ]
    """<p>Information about the lifecycle policies in your account.</p>"""
    total_policy_count: NotRequired["int"]
    """<p>The total number of OpenSearch Serverless security policies and configurations in your account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetPoliciesStatsResponse:
    out: GetPoliciesStatsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessPolicyStats") is not None:
        import capo_opensearchserverless.types.access_policy_stats

        out["access_policy_stats"] = (
            capo_opensearchserverless.types.access_policy_stats._deserialize_aws_json_1_0(
                data["AccessPolicyStats"]
            )
        )
    if data.get("SecurityPolicyStats") is not None:
        import capo_opensearchserverless.types.security_policy_stats

        out["security_policy_stats"] = (
            capo_opensearchserverless.types.security_policy_stats._deserialize_aws_json_1_0(
                data["SecurityPolicyStats"]
            )
        )
    if data.get("SecurityConfigStats") is not None:
        import capo_opensearchserverless.types.security_config_stats

        out["security_config_stats"] = (
            capo_opensearchserverless.types.security_config_stats._deserialize_aws_json_1_0(
                data["SecurityConfigStats"]
            )
        )
    if data.get("LifecyclePolicyStats") is not None:
        import capo_opensearchserverless.types.lifecycle_policy_stats

        out["lifecycle_policy_stats"] = (
            capo_opensearchserverless.types.lifecycle_policy_stats._deserialize_aws_json_1_0(
                data["LifecyclePolicyStats"]
            )
        )
    if data.get("TotalPolicyCount") is not None:
        out["total_policy_count"] = data["TotalPolicyCount"]
    return out
