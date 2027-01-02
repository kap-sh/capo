"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#PolicyDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.policy_attribute_descriptions
    import capo_elastic_load_balancing.types.policy_name
    import capo_elastic_load_balancing.types.policy_type_name


class PolicyDescription(TypedDict, closed=True):
    policy_name: NotRequired["capo_elastic_load_balancing.types.policy_name.PolicyName"]
    """<p>The name of the policy.</p>"""
    policy_type_name: NotRequired[
        "capo_elastic_load_balancing.types.policy_type_name.PolicyTypeName"
    ]
    """<p>The name of the policy type.</p>"""
    policy_attribute_descriptions: NotRequired[
        "capo_elastic_load_balancing.types.policy_attribute_descriptions.PolicyAttributeDescriptions"
    ]
    """<p>The policy attributes.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyDescription:
    out: PolicyDescription = {}  # type: ignore[typeddict-item]
    child_policy_name = el.find("PolicyName")
    if child_policy_name is not None:
        out["policy_name"] = str(child_policy_name.text or "")
    child_policy_type_name = el.find("PolicyTypeName")
    if child_policy_type_name is not None:
        out["policy_type_name"] = str(child_policy_type_name.text or "")
    child_policy_attribute_descriptions = el.find("PolicyAttributeDescriptions")
    if child_policy_attribute_descriptions is not None:
        import capo_elastic_load_balancing.types.policy_attribute_descriptions

        out["policy_attribute_descriptions"] = (
            capo_elastic_load_balancing.types.policy_attribute_descriptions._deserialize_query(
                child_policy_attribute_descriptions
            )
        )
    return out
