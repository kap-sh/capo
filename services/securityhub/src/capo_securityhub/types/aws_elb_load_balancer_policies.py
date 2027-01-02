"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLoadBalancerPolicies``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elb_app_cookie_stickiness_policies
    import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies
    import capo_securityhub.types.string_list


class AwsElbLoadBalancerPolicies(TypedDict, closed=True):
    app_cookie_stickiness_policies: NotRequired[
        "capo_securityhub.types.aws_elb_app_cookie_stickiness_policies.AwsElbAppCookieStickinessPolicies"
    ]
    """<p>The stickiness policies that are created using <code>CreateAppCookieStickinessPolicy</code>.</p>"""
    lb_cookie_stickiness_policies: NotRequired[
        "capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies.AwsElbLbCookieStickinessPolicies"
    ]
    """<p>The stickiness policies that are created using <code>CreateLBCookieStickinessPolicy</code>.</p>"""
    other_policies: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>The policies other than the stickiness policies.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLoadBalancerPolicies) -> dict:
    out: dict = {}
    if "app_cookie_stickiness_policies" in value:
        import capo_securityhub.types.aws_elb_app_cookie_stickiness_policies

        out["AppCookieStickinessPolicies"] = (
            capo_securityhub.types.aws_elb_app_cookie_stickiness_policies._serialize_json(
                value["app_cookie_stickiness_policies"]
            )
        )
    if "lb_cookie_stickiness_policies" in value:
        import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies

        out["LbCookieStickinessPolicies"] = (
            capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies._serialize_json(
                value["lb_cookie_stickiness_policies"]
            )
        )
    if "other_policies" in value:
        import capo_securityhub.types.string_list

        out["OtherPolicies"] = capo_securityhub.types.string_list._serialize_json(
            value["other_policies"]
        )
    return out


def _deserialize_json(data: dict) -> AwsElbLoadBalancerPolicies:
    out: AwsElbLoadBalancerPolicies = {}  # type: ignore[typeddict-item]
    if data.get("AppCookieStickinessPolicies") is not None:
        import capo_securityhub.types.aws_elb_app_cookie_stickiness_policies

        out["app_cookie_stickiness_policies"] = (
            capo_securityhub.types.aws_elb_app_cookie_stickiness_policies._deserialize_json(
                data["AppCookieStickinessPolicies"]
            )
        )
    if data.get("LbCookieStickinessPolicies") is not None:
        import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies

        out["lb_cookie_stickiness_policies"] = (
            capo_securityhub.types.aws_elb_lb_cookie_stickiness_policies._deserialize_json(
                data["LbCookieStickinessPolicies"]
            )
        )
    if data.get("OtherPolicies") is not None:
        import capo_securityhub.types.string_list

        out["other_policies"] = capo_securityhub.types.string_list._deserialize_json(
            data["OtherPolicies"]
        )
    return out
