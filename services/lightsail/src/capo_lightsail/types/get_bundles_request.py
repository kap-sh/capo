"""Generated from Smithy shape ``com.amazonaws.lightsail#GetBundlesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.app_category
    import capo_lightsail.types.boolean
    import capo_lightsail.types.string


class GetBundlesRequest(TypedDict, closed=True):
    include_inactive: NotRequired["capo_lightsail.types.boolean.boolean"]
    """<p>A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your request.</p>"""
    page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>To get a page token, perform an initial <code>GetBundles</code> request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request.</p>"""
    app_category: NotRequired["capo_lightsail.types.app_category.AppCategory"]
    """<p>Returns a list of bundles that are specific to Lightsail for Research.</p> <important> <p>You must use this parameter to view Lightsail for Research bundles.</p> </important>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetBundlesRequest) -> dict:
    out: dict = {}
    if "include_inactive" in value:
        out["includeInactive"] = value["include_inactive"]
    if "page_token" in value:
        out["pageToken"] = value["page_token"]
    if "app_category" in value:
        import capo_lightsail.types.app_category

        out["appCategory"] = capo_lightsail.types.app_category._serialize_aws_json_1_1(
            value["app_category"]
        )
    return out
