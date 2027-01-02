"""Generated from Smithy shape ``com.amazonaws.ses#GetIdentityPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.policy_map


class GetIdentityPoliciesResponse(TypedDict, closed=True):
    policies: "capo_ses.types.policy_map.PolicyMap"
    """<p>A map of policy names to policies.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetIdentityPoliciesResponse:
    out: GetIdentityPoliciesResponse = {}  # type: ignore[typeddict-item]
    child_policies = el.find("Policies")
    if child_policies is not None:
        import capo_ses.types.policy_map

        out["policies"] = capo_ses.types.policy_map._deserialize_query(child_policies)
    else:
        out["policies"] = {}
    return out
