"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GetEventSelectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.advanced_event_selectors
    import capo_cloudtrail.types.event_selectors
    import capo_cloudtrail.types.string


class GetEventSelectorsResponse(TypedDict, closed=True):
    trail_arn: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The specified trail ARN that has the event selectors.</p>"""
    event_selectors: NotRequired["capo_cloudtrail.types.event_selectors.EventSelectors"]
    """<p>The event selectors that are configured for the trail.</p>"""
    advanced_event_selectors: NotRequired[
        "capo_cloudtrail.types.advanced_event_selectors.AdvancedEventSelectors"
    ]
    """<p> The advanced event selectors that are configured for the trail. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetEventSelectorsResponse:
    out: GetEventSelectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrailARN") is not None:
        out["trail_arn"] = data["TrailARN"]
    if data.get("EventSelectors") is not None:
        import capo_cloudtrail.types.event_selectors

        out["event_selectors"] = (
            capo_cloudtrail.types.event_selectors._deserialize_aws_json_1_1(
                data["EventSelectors"]
            )
        )
    if data.get("AdvancedEventSelectors") is not None:
        import capo_cloudtrail.types.advanced_event_selectors

        out["advanced_event_selectors"] = (
            capo_cloudtrail.types.advanced_event_selectors._deserialize_aws_json_1_1(
                data["AdvancedEventSelectors"]
            )
        )
    return out
