"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbAppCookieStickinessPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsElbAppCookieStickinessPolicy(TypedDict, closed=True):
    cookie_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the application cookie used for stickiness.</p>"""
    policy_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The mnemonic name for the policy being created. The name must be unique within the set of policies for the load balancer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbAppCookieStickinessPolicy) -> dict:
    out: dict = {}
    if "cookie_name" in value:
        out["CookieName"] = value["cookie_name"]
    if "policy_name" in value:
        out["PolicyName"] = value["policy_name"]
    return out


def _deserialize_json(data: dict) -> AwsElbAppCookieStickinessPolicy:
    out: AwsElbAppCookieStickinessPolicy = {}  # type: ignore[typeddict-item]
    if data.get("CookieName") is not None:
        out["cookie_name"] = data["CookieName"]
    if data.get("PolicyName") is not None:
        out["policy_name"] = data["PolicyName"]
    return out
