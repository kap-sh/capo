"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityModelResultResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.statistic_model_results
    import capo_glue.types.timestamp


class GetDataQualityModelResultResponse(TypedDict, closed=True):
    completed_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The timestamp when the data quality model training completed.</p>"""
    model: NotRequired["capo_glue.types.statistic_model_results.StatisticModelResults"]
    """<p>A list of <code>StatisticModelResult</code> </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataQualityModelResultResponse:
    out: GetDataQualityModelResultResponse = {}  # type: ignore[typeddict-item]
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp

        out["completed_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("Model") is not None:
        import capo_glue.types.statistic_model_results

        out["model"] = (
            capo_glue.types.statistic_model_results._deserialize_aws_json_1_1(
                data["Model"]
            )
        )
    return out
