"""Generated from Smithy shape ``com.amazonaws.quicksight#ContributionAnalysisTimeRanges``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.topic_ir_filter_option


class ContributionAnalysisTimeRanges(TypedDict, closed=True):
    start_range: NotRequired[
        "capo_quicksight.types.topic_ir_filter_option.TopicIRFilterOption"
    ]
    """<p>The start range for the <code>ContributionAnalysisTimeRanges</code>.</p>"""
    end_range: NotRequired[
        "capo_quicksight.types.topic_ir_filter_option.TopicIRFilterOption"
    ]
    """<p>The end range for the <code>ContributionAnalysisTimeRanges</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContributionAnalysisTimeRanges) -> dict:
    out: dict = {}
    if "start_range" in value:
        import capo_quicksight.types.topic_ir_filter_option

        out["StartRange"] = (
            capo_quicksight.types.topic_ir_filter_option._serialize_json(
                value["start_range"]
            )
        )
    if "end_range" in value:
        import capo_quicksight.types.topic_ir_filter_option

        out["EndRange"] = capo_quicksight.types.topic_ir_filter_option._serialize_json(
            value["end_range"]
        )
    return out


def _deserialize_json(data: dict) -> ContributionAnalysisTimeRanges:
    out: ContributionAnalysisTimeRanges = {}  # type: ignore[typeddict-item]
    if data.get("StartRange") is not None:
        import capo_quicksight.types.topic_ir_filter_option

        out["start_range"] = (
            capo_quicksight.types.topic_ir_filter_option._deserialize_json(
                data["StartRange"]
            )
        )
    if data.get("EndRange") is not None:
        import capo_quicksight.types.topic_ir_filter_option

        out["end_range"] = (
            capo_quicksight.types.topic_ir_filter_option._deserialize_json(
                data["EndRange"]
            )
        )
    return out
