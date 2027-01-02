"""Generated from Smithy shape ``com.amazonaws.cloudtrail#PutEventSelectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.advanced_event_selectors
    import capo_cloudtrail.types.event_selectors
    import capo_cloudtrail.types.string


class PutEventSelectorsResponse(TypedDict, closed=True):
    trail_arn: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Specifies the ARN of the trail that was updated with event selectors. The following is the format of a trail ARN.</p> <p> <code>arn:aws:cloudtrail:us-east-2:123456789012:trail/MyTrail</code> </p>"""
    event_selectors: NotRequired["capo_cloudtrail.types.event_selectors.EventSelectors"]
    """<p>Specifies the event selectors configured for your trail.</p>"""
    advanced_event_selectors: NotRequired[
        "capo_cloudtrail.types.advanced_event_selectors.AdvancedEventSelectors"
    ]
    """<p>Specifies the advanced event selectors configured for your trail.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutEventSelectorsResponse:
    out: PutEventSelectorsResponse = {}  # type: ignore[typeddict-item]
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
