"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLbCookieStickinessPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.long
    import capo_securityhub.types.non_empty_string


class AwsElbLbCookieStickinessPolicy(TypedDict, closed=True):
    cookie_expiration_period: NotRequired["capo_securityhub.types.long.Long"]
    """<p>The amount of time, in seconds, after which the cookie is considered stale. If an expiration period is not specified, the stickiness session lasts for the duration of the browser session.</p>"""
    policy_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the policy. The name must be unique within the set of policies for the load balancer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLbCookieStickinessPolicy) -> dict:
    out: dict = {}
    if "cookie_expiration_period" in value:
        out["CookieExpirationPeriod"] = value["cookie_expiration_period"]
    if "policy_name" in value:
        out["PolicyName"] = value["policy_name"]
    return out


def _deserialize_json(data: dict) -> AwsElbLbCookieStickinessPolicy:
    out: AwsElbLbCookieStickinessPolicy = {}  # type: ignore[typeddict-item]
    if data.get("CookieExpirationPeriod") is not None:
        out["cookie_expiration_period"] = data["CookieExpirationPeriod"]
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    return out
