"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#EffectiveLifecyclePolicyDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_type
    import capo_opensearchserverless.types.policy_name
    import capo_opensearchserverless.types.resource
    import capo_opensearchserverless.types.resource_type


class EffectiveLifecyclePolicyDetail(TypedDict, closed=True):
    type: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_type.LifecyclePolicyType"
    ]
    """<p>The type of lifecycle policy.</p>"""
    resource: NotRequired["capo_opensearchserverless.types.resource.Resource"]
    """<p>The name of the OpenSearch Serverless index resource.</p>"""
    policy_name: NotRequired["capo_opensearchserverless.types.policy_name.PolicyName"]
    """<p>The name of the lifecycle policy.</p>"""
    resource_type: NotRequired[
        "capo_opensearchserverless.types.resource_type.ResourceType"
    ]
    """<p>The type of OpenSearch Serverless resource. Currently, the only supported resource is <code>index</code>.</p>"""
    retention_period: NotRequired["str"]
    """<p>The minimum number of index retention in days or hours. This is an optional parameter that will return only if it’s set.</p>"""
    no_min_retention_period: NotRequired["bool"]
    """<p>The minimum number of index retention days set. That is an optional param that will return as <code>true</code> if the minimum number of days or hours is not set to a index resource.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EffectiveLifecyclePolicyDetail:
    out: EffectiveLifecyclePolicyDetail = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("retentionPeriod") is not None:
        out["retention_period"] = data["retentionPeriod"]
    if data.get("noMinRetentionPeriod") is not None:
        out["no_min_retention_period"] = data["noMinRetentionPeriod"]
    return out
