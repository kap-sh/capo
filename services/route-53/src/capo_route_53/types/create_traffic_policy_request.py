"""Generated from Smithy shape ``com.amazonaws.route53#CreateTrafficPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.traffic_policy_comment
    import capo_route_53.types.traffic_policy_document
    import capo_route_53.types.traffic_policy_name


class CreateTrafficPolicyRequest(TypedDict, closed=True):
    name: "capo_route_53.types.traffic_policy_name.TrafficPolicyName"
    """<p>The name of the traffic policy.</p>"""
    document: "capo_route_53.types.traffic_policy_document.TrafficPolicyDocument"
    """<p>The definition of this traffic policy in JSON format. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/api-policies-traffic-policy-document-format.html">Traffic Policy Document Format</a>.</p>"""
    comment: NotRequired[
        "capo_route_53.types.traffic_policy_comment.TrafficPolicyComment"
    ]
    """<p>(Optional) Any comments that you want to include about the traffic policy.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateTrafficPolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Name").text = str(value["name"])
    SubElement(el, "Document").text = str(value["document"])
    if "comment" in value:
        SubElement(el, "Comment").text = str(value["comment"])
