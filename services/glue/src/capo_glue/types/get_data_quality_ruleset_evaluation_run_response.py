"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityRulesetEvaluationRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_evaluation_run_additional_run_options
    import capo_glue.types.data_quality_result_id_list
    import capo_glue.types.data_source
    import capo_glue.types.data_source_map
    import capo_glue.types.execution_time
    import capo_glue.types.generic_string
    import capo_glue.types.hash_string
    import capo_glue.types.nullable_integer
    import capo_glue.types.role_string
    import capo_glue.types.ruleset_names
    import capo_glue.types.task_status_type
    import capo_glue.types.timeout
    import capo_glue.types.timestamp


class GetDataQualityRulesetEvaluationRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run identifier associated with this run.</p>"""
    data_source: NotRequired["capo_glue.types.data_source.DataSource"]
    """<p>The data source (an Glue table) associated with this evaluation run.</p>"""
    role: NotRequired["capo_glue.types.role_string.RoleString"]
    """<p>An IAM role supplied to encrypt the results of the run.</p>"""
    number_of_workers: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>The number of <code>G.1X</code> workers to be used in the run. The default is 5.</p>"""
    timeout: NotRequired["capo_glue.types.timeout.Timeout"]
    """<p>The timeout for a run in minutes. This is the maximum time that a run can consume resources before it is terminated and enters <code>TIMEOUT</code> status. The default is 2,880 minutes (48 hours).</p>"""
    additional_run_options: NotRequired[
        "capo_glue.types.data_quality_evaluation_run_additional_run_options.DataQualityEvaluationRunAdditionalRunOptions"
    ]
    """<p>Additional run options you can specify for an evaluation run.</p>"""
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
    ruleset_names: NotRequired["capo_glue.types.ruleset_names.RulesetNames"]
    """<p>A list of ruleset names for the run. Currently, this parameter takes only one Ruleset name.</p>"""
    result_ids: NotRequired[
        "capo_glue.types.data_quality_result_id_list.DataQualityResultIdList"
    ]
    """<p>A list of result IDs for the data quality results for the run.</p>"""
    additional_data_sources: NotRequired[
        "capo_glue.types.data_source_map.DataSourceMap"
    ]
    """<p>A map of reference strings to additional data sources you can specify for an evaluation run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataQualityRulesetEvaluationRunResponse:
    out: GetDataQualityRulesetEvaluationRunResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("AdditionalRunOptions") is not None:
        import capo_glue.types.data_quality_evaluation_run_additional_run_options

        out["additional_run_options"] = (
            capo_glue.types.data_quality_evaluation_run_additional_run_options._deserialize_aws_json_1_1(
                data["AdditionalRunOptions"]
            )
        )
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
    if data.get("RulesetNames") is not None:
        import capo_glue.types.ruleset_names

        out["ruleset_names"] = capo_glue.types.ruleset_names._deserialize_aws_json_1_1(
            data["RulesetNames"]
        )
    if data.get("ResultIds") is not None:
        import capo_glue.types.data_quality_result_id_list

        out["result_ids"] = (
            capo_glue.types.data_quality_result_id_list._deserialize_aws_json_1_1(
                data["ResultIds"]
            )
        )
    if data.get("AdditionalDataSources") is not None:
        import capo_glue.types.data_source_map

        out["additional_data_sources"] = (
            capo_glue.types.data_source_map._deserialize_aws_json_1_1(
                data["AdditionalDataSources"]
            )
        )
    return out
