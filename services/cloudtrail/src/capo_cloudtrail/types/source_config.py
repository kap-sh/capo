"""Generated from Smithy shape ``com.amazonaws.cloudtrail#SourceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.advanced_event_selectors
    import capo_cloudtrail.types.boolean


class SourceConfig(TypedDict, closed=True):
    apply_to_all_regions: NotRequired["capo_cloudtrail.types.boolean.Boolean"]
    """<p> Specifies whether the channel applies to a single Region or to all Regions.</p>"""
    advanced_event_selectors: NotRequired[
        "capo_cloudtrail.types.advanced_event_selectors.AdvancedEventSelectors"
    ]
    """<p> The advanced event selectors that are configured for the channel.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SourceConfig:
    out: SourceConfig = {}  # type: ignore[typeddict-item]
    if data.get("ApplyToAllRegions") is not None:
        out["apply_to_all_regions"] = data["ApplyToAllRegions"]
    if data.get("AdvancedEventSelectors") is not None:
        import capo_cloudtrail.types.advanced_event_selectors

        out["advanced_event_selectors"] = (
            capo_cloudtrail.types.advanced_event_selectors._deserialize_aws_json_1_1(
                data["AdvancedEventSelectors"]
            )
        )
    return out
