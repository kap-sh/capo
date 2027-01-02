"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityRuleRecommendationRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_rule_recommendation_run_additional_run_options
    import capo_glue.types.data_quality_ruleset_string
    import capo_glue.types.data_source
    import capo_glue.types.execution_time
    import capo_glue.types.generic_string
    import capo_glue.types.hash_string
    import capo_glue.types.name_string
    import capo_glue.types.nullable_integer
    import capo_glue.types.recommendation_mode
    import capo_glue.types.role_string
    import capo_glue.types.task_status_type
    import capo_glue.types.timeout
    import capo_glue.types.timestamp


class GetDataQualityRuleRecommendationRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run identifier associated with this run.</p>"""
    data_source: NotRequired["capo_glue.types.data_source.DataSource"]
    """<p>The data source (an Glue table) associated with this run.</p>"""
    role: NotRequired["capo_glue.types.role_string.RoleString"]
    """<p>The IAM role that Glue assumes to access resources for the run.</p>"""
    number_of_workers: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>The number of <code>G.1X</code> workers to be used in the run. The default is 5.</p>"""
    timeout: NotRequired["capo_glue.types.timeout.Timeout"]
    """<p>The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters <code>TIMEOUT</code> status. The default is 2,880 minutes (48 hours).</p>"""
    status: NotRequired["capo_glue.types.task_status_type.TaskStatusType"]
    """<p>The status for this run.</p>"""
    error_string: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The error strings that are associated with the run.</p>"""
    started_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when this run started.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>A timestamp. The last point in time when this data quality rule recommendation run was modified.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when this run was completed.</p>"""
    execution_time: "capo_glue.types.execution_time.ExecutionTime"
    """<p>The amount of time (in seconds) that the run consumed resources.</p>"""
    recommended_ruleset: NotRequired[
        "capo_glue.types.data_quality_ruleset_string.DataQualityRulesetString"
    ]
    """<p>When a start rule recommendation run completes, it creates a recommended ruleset (a set of rules). This member has those rules in Data Quality Definition Language (DQDL) format.</p>"""
    created_ruleset_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the ruleset that was created by the run.</p>"""
    data_quality_security_configuration: NotRequired[
        "capo_glue.types.name_string.NameString"
    ]
    """<p>The name of the security configuration created with the data quality encryption option.</p>"""
    additional_run_options: NotRequired[
        "capo_glue.types.data_quality_rule_recommendation_run_additional_run_options.DataQualityRuleRecommendationRunAdditionalRunOptions"
    ]
    """<p>Additional run options you can specify for a recommendation run.</p>"""
    recommendation_mode: NotRequired[
        "capo_glue.types.recommendation_mode.RecommendationMode"
    ]
    """<p>The mode that Glue Data Quality uses to recommend rules.</p> <p>The default is <code>BASIC</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetDataQualityRuleRecommendationRunResponse:
    out: GetDataQualityRuleRecommendationRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    if data.get("DataSource") is not None:
        import capo_glue.types.data_source

        out["data_source"] = capo_glue.types.data_source._deserialize_aws_json_1_1(
            data["DataSource"]
        )
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    if data.get("NumberOfWorkers") is not None:
        out["number_of_workers"] = data["NumberOfWorkers"]
    if data.get("Timeout") is not None:
        out["timeout"] = data["Timeout"]
    if data.get("Status") is not None:
        import capo_glue.types.task_status_type

        out["status"] = capo_glue.types.task_status_type._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ErrorString") is not None:
        out["error_string"] = data["ErrorString"]
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp

        out["started_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp

        out["last_modified_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastModifiedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp

        out["completed_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("ExecutionTime") is not None:
        out["execution_time"] = data["ExecutionTime"]
    else:
        out["execution_time"] = 0
    if data.get("RecommendedRuleset") is not None:
        out["recommended_ruleset"] = data["RecommendedRuleset"]
    if data.get("CreatedRulesetName") is not None:
        out["created_ruleset_name"] = data["CreatedRulesetName"]
    if data.get("DataQualitySecurityConfiguration") is not None:
        out["data_quality_security_configuration"] = data[
            "DataQualitySecurityConfiguration"
        ]
    if data.get("AdditionalRunOptions") is not None:
        import capo_glue.types.data_quality_rule_recommendation_run_additional_run_options

        out["additional_run_options"] = (
            capo_glue.types.data_quality_rule_recommendation_run_additional_run_options._deserialize_aws_json_1_1(
                data["AdditionalRunOptions"]
            )
        )
    if data.get("RecommendationMode") is not None:
        import capo_glue.types.recommendation_mode

        out["recommendation_mode"] = (
            capo_glue.types.recommendation_mode._deserialize_aws_json_1_1(
                data["RecommendationMode"]
            )
        )
    return out
