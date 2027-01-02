"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityRulesetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_string
    import capo_glue.types.data_quality_target_table
    import capo_glue.types.description_string
    import capo_glue.types.hash_string
    import capo_glue.types.name_string
    import capo_glue.types.timestamp


class GetDataQualityRulesetResponse(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the ruleset.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the ruleset.</p>"""
    ruleset: NotRequired[
        "capo_glue.types.data_quality_ruleset_string.DataQualityRulesetString"
    ]
    """<p>A Data Quality Definition Language (DQDL) ruleset. For more information, see the Glue developer guide.</p>"""
    target_table: NotRequired[
        "capo_glue.types.data_quality_target_table.DataQualityTargetTable"
    ]
    """<p>The name and database name of the target table.</p>"""
    created_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>A timestamp. The time and date that this data quality ruleset was created.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>A timestamp. The last point in time when this data quality ruleset was modified.</p>"""
    recommendation_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>When a ruleset was created from a recommendation run, this run ID is generated to link the two together.</p>"""
    data_quality_security_configuration: NotRequired[
        "capo_glue.types.name_string.NameString"
    ]
    """<p>The name of the security configuration created with the data quality encryption option.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataQualityRulesetResponse:
    out: GetDataQualityRulesetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Ruleset") is not None:
        out["ruleset"] = data["Ruleset"]
    if data.get("TargetTable") is not None:
        import capo_glue.types.data_quality_target_table

        out["target_table"] = (
            capo_glue.types.data_quality_target_table._deserialize_aws_json_1_1(
                data["TargetTable"]
            )
        )
    if data.get("CreatedOn") is not None:
        import capo_glue.types.timestamp

        out["created_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedOn"]
        )
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp

        out["last_modified_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastModifiedOn"]
        )
    if data.get("RecommendationRunId") is not None:
        out["recommendation_run_id"] = data["RecommendationRunId"]
    if data.get("DataQualitySecurityConfiguration") is not None:
        out["data_quality_security_configuration"] = data[
            "DataQualitySecurityConfiguration"
        ]
    return out
