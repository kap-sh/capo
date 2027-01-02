"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AppCookieStickinessPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.app_cookie_stickiness_policy

AppCookieStickinessPolicies: TypeAlias = list[
    "capo_elastic_load_balancing.types.app_cookie_stickiness_policy.AppCookieStickinessPolicy"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AppCookieStickinessPolicies:
    import capo_elastic_load_balancing.types.app_cookie_stickiness_policy

    out: AppCookieStickinessPolicies = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing.types.app_cookie_stickiness_policy._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AppCookieStickinessPolicies:
    import capo_elastic_load_balancing.types.app_cookie_stickiness_policy

    out: AppCookieStickinessPolicies = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing.types.app_cookie_stickiness_policy._deserialize_query(
                child
            )
        )
    return out
