"""Generated from Smithy shape ``com.amazonaws.wafv2#ListAPIKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_key_summaries
    import capo_wafv2.types.next_marker
    import capo_wafv2.types.output_url


class ListAPIKeysResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_wafv2.types.next_marker.NextMarker"]
    """<p>When you request a list of objects with a <code>Limit</code> setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a <code>NextMarker</code> value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.</p>"""
    api_key_summaries: NotRequired["capo_wafv2.types.api_key_summaries.APIKeySummaries"]
    """<p>The array of key summaries. If you specified a <code>Limit</code> in your request, this might not be the full list. </p>"""
    application_integration_url: NotRequired["capo_wafv2.types.output_url.OutputUrl"]
    """<p>The CAPTCHA application integration URL, for use in your JavaScript implementation. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAPIKeysResponse:
    out: ListAPIKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("APIKeySummaries") is not None:
        import capo_wafv2.types.api_key_summaries

        out["api_key_summaries"] = (
            capo_wafv2.types.api_key_summaries._deserialize_aws_json_1_1(
                data["APIKeySummaries"]
            )
        )
    if data.get("ApplicationIntegrationURL") is not None:
        out["application_integration_url"] = data["ApplicationIntegrationURL"]
    return out
