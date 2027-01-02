"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateOriginRequestPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_request_policy_config


class CreateOriginRequestPolicyRequest(TypedDict, closed=True):
    origin_request_policy_config: (
        "capo_cloudfront.types.origin_request_policy_config.OriginRequestPolicyConfig"
    )
    """<p>An origin request policy configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateOriginRequestPolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.origin_request_policy_config

    capo_cloudfront.types.origin_request_policy_config._serialize_xml(
        value["origin_request_policy_config"], el, "OriginRequestPolicyConfig"
    )
