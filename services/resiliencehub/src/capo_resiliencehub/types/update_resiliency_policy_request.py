"""Generated from Smithy shape ``com.amazonaws.resiliencehub#UpdateResiliencyPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.arn
    import capo_resiliencehub.types.data_location_constraint
    import capo_resiliencehub.types.disruption_policy
    import capo_resiliencehub.types.entity_description
    import capo_resiliencehub.types.entity_name
    import capo_resiliencehub.types.resiliency_policy_tier


class UpdateResiliencyPolicyRequest(TypedDict, closed=True):
    policy_arn: "capo_resiliencehub.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the resiliency policy. The format for this ARN is: arn:<code>partition</code>:resiliencehub:<code>region</code>:<code>account</code>:resiliency-policy/<code>policy-id</code>. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html"> Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i> guide.</p>"""
    policy_name: NotRequired["capo_resiliencehub.types.entity_name.EntityName"]
    """<p>Name of the resiliency policy.</p>"""
    policy_description: NotRequired[
        "capo_resiliencehub.types.entity_description.EntityDescription"
    ]
    """<p>Description of the resiliency policy.</p>"""
    data_location_constraint: NotRequired[
        "capo_resiliencehub.types.data_location_constraint.DataLocationConstraint"
    ]
    """<p>Specifies a high-level geographical location constraint for where your resilience policy data can be stored.</p>"""
    tier: NotRequired[
        "capo_resiliencehub.types.resiliency_policy_tier.ResiliencyPolicyTier"
    ]
    """<p>The tier for this resiliency policy, ranging from the highest severity (<code>MissionCritical</code>) to lowest (<code>NonCritical</code>).</p>"""
    policy: NotRequired["capo_resiliencehub.types.disruption_policy.DisruptionPolicy"]
    """<p>Resiliency policy to be created, including the recovery time objective (RTO) and recovery point objective (RPO) in seconds.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateResiliencyPolicyRequest) -> dict:
    out: dict = {}
    out["policyArn"] = value["policy_arn"]
    if "policy_name" in value:
        out["policyName"] = value["policy_name"]
    if "policy_description" in value:
        out["policyDescription"] = value["policy_description"]
    if "data_location_constraint" in value:
        import capo_resiliencehub.types.data_location_constraint

        out["dataLocationConstraint"] = (
            capo_resiliencehub.types.data_location_constraint._serialize_json(
                value["data_location_constraint"]
            )
        )
    if "tier" in value:
        import capo_resiliencehub.types.resiliency_policy_tier

        out["tier"] = capo_resiliencehub.types.resiliency_policy_tier._serialize_json(
            value["tier"]
        )
    if "policy" in value:
        import capo_resiliencehub.types.disruption_policy

        out["policy"] = capo_resiliencehub.types.disruption_policy._serialize_json(
            value["policy"]
        )
    return out
