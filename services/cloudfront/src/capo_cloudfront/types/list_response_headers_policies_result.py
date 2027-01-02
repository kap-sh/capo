"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListResponseHeadersPoliciesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.response_headers_policy_list


class ListResponseHeadersPoliciesResult(TypedDict, closed=True):
    response_headers_policy_list: NotRequired[
        "capo_cloudfront.types.response_headers_policy_list.ResponseHeadersPolicyList"
    ]
    """<p>A list of response headers policies.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListResponseHeadersPoliciesResult:
    out: ListResponseHeadersPoliciesResult = {}  # type: ignore[typeddict-item]
    child_response_headers_policy_list = el.find("ResponseHeadersPolicyList")
    if child_response_headers_policy_list is not None:
        import capo_cloudfront.types.response_headers_policy_list

        out["response_headers_policy_list"] = (
            capo_cloudfront.types.response_headers_policy_list._deserialize_xml(
                child_response_headers_policy_list
            )
        )
    return out
