"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityRulesetEvaluationRunFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_source
    import capo_glue.types.name_string
    import capo_glue.types.timestamp


class DataQualityRulesetEvaluationRunFilter(TypedDict, closed=True):
    data_source: "capo_glue.types.data_source.DataSource"
    """<p>Filter based on a data source (an Glue table) associated with the run.</p>"""
    started_before: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter results by runs that started before this time.</p>"""
    started_after: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>Filter results by runs that started after this time.</p>"""
    ruleset_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Filter results by the name of the ruleset.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityRulesetEvaluationRunFilter) -> dict:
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
    if "ruleset_name" in value:
        out["RulesetName"] = value["ruleset_name"]
    return out
