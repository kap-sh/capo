"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLBCookieStickinessPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.cookie_expiration_period
    import capo_elastic_load_balancing.types.policy_name


class CreateLBCookieStickinessPolicyInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    policy_name: "capo_elastic_load_balancing.types.policy_name.PolicyName"
    """<p>The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This name must be unique within the set of policies for this load balancer.</p>"""
    cookie_expiration_period: NotRequired[
        "capo_elastic_load_balancing.types.cookie_expiration_period.CookieExpirationPeriod"
    ]
    """<p>The time period, in seconds, after which the cookie should be considered stale. If you do not specify this parameter, the default value is 0, which indicates that the sticky session should last for the duration of the browser session.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateLBCookieStickinessPolicyInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    pairs.append((f"{key_prefix}PolicyName", str(value["policy_name"])))
    if "cookie_expiration_period" in value:
        pairs.append(
            (
                f"{key_prefix}CookieExpirationPeriod",
                str(value["cookie_expiration_period"]),
            )
        )
