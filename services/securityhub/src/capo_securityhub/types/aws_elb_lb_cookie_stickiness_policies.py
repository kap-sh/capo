"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLbCookieStickinessPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy

AwsElbLbCookieStickinessPolicies: TypeAlias = list[
    "capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy.AwsElbLbCookieStickinessPolicy"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLbCookieStickinessPolicies) -> list:
    import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsElbLbCookieStickinessPolicies:
    import capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy

    out: AwsElbLbCookieStickinessPolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_elb_lb_cookie_stickiness_policy._deserialize_json(
                item
            )
        )
    return out
