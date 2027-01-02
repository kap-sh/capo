"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeLoadBalancerPolicyTypesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.policy_type_names


class DescribeLoadBalancerPolicyTypesInput(TypedDict, closed=True):
    policy_type_names: NotRequired[
        "capo_elastic_load_balancing.types.policy_type_names.PolicyTypeNames"
    ]
    """<p>The names of the policy types. If no names are specified, describes all policy types defined by Elastic Load Balancing.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeLoadBalancerPolicyTypesInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "policy_type_names" in value:
        import capo_elastic_load_balancing.types.policy_type_names

        capo_elastic_load_balancing.types.policy_type_names._serialize_query(
            value["policy_type_names"], pairs, f"{key_prefix}PolicyTypeNames"
        )
