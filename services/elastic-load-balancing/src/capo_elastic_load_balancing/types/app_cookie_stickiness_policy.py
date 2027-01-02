"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AppCookieStickinessPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.cookie_name
    import capo_elastic_load_balancing.types.policy_name


class AppCookieStickinessPolicy(TypedDict, closed=True):
    policy_name: NotRequired["capo_elastic_load_balancing.types.policy_name.PolicyName"]
    """<p>The mnemonic name for the policy being created. The name must be unique within a set of policies for this load balancer.</p>"""
    cookie_name: NotRequired["capo_elastic_load_balancing.types.cookie_name.CookieName"]
    """<p>The name of the application cookie used for stickiness.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AppCookieStickinessPolicy:
    out: AppCookieStickinessPolicy = {}  # type: ignore[typeddict-item]
    child_policy_name = el.find("PolicyName")
    if child_policy_name is not None:
        out["policy_name"] = str(child_policy_name.text or "")
    child_cookie_name = el.find("CookieName")
    if child_cookie_name is not None:
        out["cookie_name"] = str(child_cookie_name.text or "")
    return out
