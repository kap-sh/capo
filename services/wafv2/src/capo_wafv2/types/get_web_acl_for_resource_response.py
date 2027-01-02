"""Generated from Smithy shape ``com.amazonaws.wafv2#GetWebACLForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.web_acl


class GetWebACLForResourceResponse(TypedDict, closed=True):
    web_acl: NotRequired["capo_wafv2.types.web_acl.WebACL"]
    """<p>The web ACL that is associated with the resource. If there is no associated resource, WAF returns a null web ACL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetWebACLForResourceResponse:
    out: GetWebACLForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("WebACL") is not None:
        import capo_wafv2.types.web_acl

        out["web_acl"] = capo_wafv2.types.web_acl._deserialize_aws_json_1_1(
            data["WebACL"]
        )
    return out
