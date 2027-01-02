"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetOriginRequestPolicyConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_request_policy_config
    import capo_cloudfront.types.string


class GetOriginRequestPolicyConfigResult(TypedDict, closed=True):
    origin_request_policy_config: NotRequired[
        "capo_cloudfront.types.origin_request_policy_config.OriginRequestPolicyConfig"
    ]
    """<p>The origin request policy configuration.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the origin request policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetOriginRequestPolicyConfigResult:
    out: GetOriginRequestPolicyConfigResult = {}  # type: ignore[typeddict-item]
    child_origin_request_policy_config = el.find("OriginRequestPolicyConfig")
    if child_origin_request_policy_config is not None:
        import capo_cloudfront.types.origin_request_policy_config

        out["origin_request_policy_config"] = (
            capo_cloudfront.types.origin_request_policy_config._deserialize_xml(
                child_origin_request_policy_config
            )
        )
    return out
