"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#StartRecommendationReportGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.group_ids
    import capo_migrationhubstrategy.types.output_format


class StartRecommendationReportGenerationRequest(TypedDict, closed=True):
    output_format: NotRequired[
        "capo_migrationhubstrategy.types.output_format.OutputFormat"
    ]
    """<p> The output format for the recommendation report file. The default format is Microsoft Excel. </p>"""
    group_id_filter: NotRequired["capo_migrationhubstrategy.types.group_ids.GroupIds"]
    """<p> Groups the resources in the recommendation report with a unique name. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartRecommendationReportGenerationRequest) -> dict:
    out: dict = {}
    if "output_format" in value:
        out["outputFormat"] = value["output_format"]
    if "group_id_filter" in value:
        import capo_migrationhubstrategy.types.group_ids

        out["groupIdFilter"] = (
            capo_migrationhubstrategy.types.group_ids._serialize_json(
                value["group_id_filter"]
            )
        )
    return out
