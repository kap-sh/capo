"""Generated from Smithy shape ``com.amazonaws.route53#GetAccountLimitRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.account_limit_type


class GetAccountLimitRequest(TypedDict, closed=True):
    type: "capo_route_53.types.account_limit_type.AccountLimitType"
    """<p>The limit that you want to get. Valid values include the following:</p> <ul> <li> <p> <b>MAX_HEALTH_CHECKS_BY_OWNER</b>: The maximum number of health checks that you can create using the current account.</p> </li> <li> <p> <b>MAX_HEALTH_CHECK_SOURCES_BY_OWNER</b>: The maximum number of health check sources that you can create using the current account.</p> </li> <li> <p> <b>MAX_HOSTED_ZONES_BY_OWNER</b>: The maximum number of hosted zones that you can create using the current account.</p> </li> <li> <p> <b>MAX_REUSABLE_DELEGATION_SETS_BY_OWNER</b>: The maximum number of reusable delegation sets that you can create using the current account.</p> </li> <li> <p> <b>MAX_TRAFFIC_POLICIES_BY_OWNER</b>: The maximum number of traffic policies that you can create using the current account.</p> </li> <li> <p> <b>MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER</b>: The maximum number of traffic policy instances that you can create using the current account. (Traffic policy instances are referred to as traffic flow policy records in the Amazon Route 53 console.)</p> </li> </ul>"""


# --- restXml ser/de ---
def serialize_xml(value: GetAccountLimitRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> GetAccountLimitRequest:
    out: GetAccountLimitRequest = {}  # type: ignore[typeddict-item]
    child_type = el.find("Type")
    if child_type is not None:
        import capo_route_53.types.account_limit_type

        out["type"] = capo_route_53.types.account_limit_type.deserialize_xml(child_type)
    else:
        import typing

        out["type"] = typing.cast(
            "capo_route_53.types.account_limit_type.AccountLimitType", ""
        )
    return out
