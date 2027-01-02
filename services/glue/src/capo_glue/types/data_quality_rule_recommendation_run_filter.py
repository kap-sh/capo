"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityRuleRecommendationRunFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_source
    import capo_glue.types.timestamp


class DataQualityRuleRecommendationRunFilter(TypedDict, closed=True):
    data_source: "capo_glue.types.data_source.DataSource"
    """<p>Filter based on a specified data source (Glue table).</p>"""
    started_before: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter based on time for results started before provided time.</p>"""
    started_after: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter based on time for results started after provided time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityRuleRecommendationRunFilter) -> dict:
    out: dict = {}
    import capo_glue.types.data_source

    out["DataSource"] = capo_glue.types.data_source._serialize_aws_json_1_1(
        value["data_source"]
    )
    if "started_before" in value:
        import capo_glue.types.timestamp

        out["StartedBefore"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["started_before"]
        )
    if "started_after" in value:
        import capo_glue.types.timestamp

        out["StartedAfter"] = capo_glue.types.timestamp._serialize_aws_json_1_1(
            value["started_after"]
        )
    return out
