"""Generated from Smithy shape ``com.amazonaws.glue#GetDataQualityResultResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_aggregated_metrics
    import capo_glue.types.data_quality_analyzer_results
    import capo_glue.types.data_quality_evaluation_run_mode
    import capo_glue.types.data_quality_observations
    import capo_glue.types.data_quality_rule_results
    import capo_glue.types.data_source
    import capo_glue.types.generic_bounded_double
    import capo_glue.types.generic_string
    import capo_glue.types.hash_string
    import capo_glue.types.name_string
    import capo_glue.types.timestamp


class GetDataQualityResultResponse(TypedDict, closed=True):
    result_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>A unique result ID for the data quality result.</p>"""
    evaluation_run_mode: NotRequired[
        "capo_glue.types.data_quality_evaluation_run_mode.DataQualityEvaluationRunMode"
    ]
    """<p>How the evaluation run that produced the result started: <code>ON_DEMAND</code> for a run started by <code>StartDataQualityRulesetEvaluationRun</code>, or <code>EVALUATION_CONFIG</code> for a run started by a data quality evaluation configuration. Not returned for results that no evaluation run produced, such as results from any ETL job.</p>"""
    data_quality_evaluation_config: NotRequired[
        "capo_glue.types.name_string.NameString"
    ]
    """<p>The name of the data quality evaluation configuration that started the evaluation run, returned when <code>EvaluationRunMode</code> is <code>EVALUATION_CONFIG</code>.</p>"""
    profile_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Profile ID for the data quality result.</p>"""
    score: NotRequired["capo_glue.types.generic_bounded_double.GenericBoundedDouble"]
    """<p>An aggregate data quality score. Represents the ratio of rules that passed to the total number of rules.</p>"""
    data_source: NotRequired["capo_glue.types.data_source.DataSource"]
    """<p>The table associated with the data quality result, if any.</p>"""
    ruleset_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the ruleset associated with the data quality result.</p>"""
    evaluation_context: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>In the context of a job in Glue Studio, each node in the canvas is typically assigned some sort of name and data quality nodes will have names. In the case of multiple nodes, the <code>evaluationContext</code> can differentiate the nodes.</p>"""
    started_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when the run for this data quality result started.</p>"""
    completed_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The date and time when the run for this data quality result was completed.</p>"""
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The job name associated with the data quality result, if any.</p>"""
    job_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The job run ID associated with the data quality result, if any.</p>"""
    ruleset_evaluation_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run ID associated with the ruleset evaluation.</p>"""
    rule_results: NotRequired[
        "capo_glue.types.data_quality_rule_results.DataQualityRuleResults"
    ]
    """<p>A list of <code>DataQualityRuleResult</code> objects representing the results for each rule.</p>"""
    analyzer_results: NotRequired[
        "capo_glue.types.data_quality_analyzer_results.DataQualityAnalyzerResults"
    ]
    """<p>A list of <code>DataQualityAnalyzerResult</code> objects representing the results for each analyzer.</p>"""
    observations: NotRequired[
        "capo_glue.types.data_quality_observations.DataQualityObservations"
    ]
    """<p>A list of <code>DataQualityObservation</code> objects representing the anomaly detection observations generated after evaluating the rules and analyzers.</p>"""
    aggregated_metrics: NotRequired[
        "capo_glue.types.data_quality_aggregated_metrics.DataQualityAggregatedMetrics"
    ]
    """<p> A summary of <code>DataQualityAggregatedMetrics</code> objects showing the total counts of processed rows and rules, including their pass/fail statistics based on row-level results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataQualityResultResponse:
    out: GetDataQualityResultResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResultId") is not None:
        out["result_id"] = data["ResultId"]
    if data.get("EvaluationRunMode") is not None:
        import capo_glue.types.data_quality_evaluation_run_mode

        out["evaluation_run_mode"] = (
            capo_glue.types.data_quality_evaluation_run_mode._deserialize_aws_json_1_1(
                data["EvaluationRunMode"]
            )
        )
    if data.get("DataQualityEvaluationConfig") is not None:
        out["data_quality_evaluation_config"] = data["DataQualityEvaluationConfig"]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    if data.get("DataSource") is not None:
        import capo_glue.types.data_source

        out["data_source"] = capo_glue.types.data_source._deserialize_aws_json_1_1(
            data["DataSource"]
        )
    if data.get("RulesetName") is not None:
        out["ruleset_name"] = data["RulesetName"]
    if data.get("EvaluationContext") is not None:
        out["evaluation_context"] = data["EvaluationContext"]
    if data.get("StartedOn") is not None:
        import capo_glue.types.timestamp

        out["started_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartedOn"]
        )
    if data.get("CompletedOn") is not None:
        import capo_glue.types.timestamp

        out["completed_on"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CompletedOn"]
        )
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobRunId") is not None:
        out["job_run_id"] = data["JobRunId"]
    if data.get("RulesetEvaluationRunId") is not None:
        out["ruleset_evaluation_run_id"] = data["RulesetEvaluationRunId"]
    if data.get("RuleResults") is not None:
        import capo_glue.types.data_quality_rule_results

        out["rule_results"] = (
            capo_glue.types.data_quality_rule_results._deserialize_aws_json_1_1(
                data["RuleResults"]
            )
        )
    if data.get("AnalyzerResults") is not None:
        import capo_glue.types.data_quality_analyzer_results

        out["analyzer_results"] = (
            capo_glue.types.data_quality_analyzer_results._deserialize_aws_json_1_1(
                data["AnalyzerResults"]
            )
        )
    if data.get("Observations") is not None:
        import capo_glue.types.data_quality_observations

        out["observations"] = (
            capo_glue.types.data_quality_observations._deserialize_aws_json_1_1(
                data["Observations"]
            )
        )
    if data.get("AggregatedMetrics") is not None:
        import capo_glue.types.data_quality_aggregated_metrics

        out["aggregated_metrics"] = (
            capo_glue.types.data_quality_aggregated_metrics._deserialize_aws_json_1_1(
                data["AggregatedMetrics"]
            )
        )
    return out


def _redact_sensitive(value: GetDataQualityResultResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rule_results" in value:
        import capo_glue.types.data_quality_rule_results

        out["rule_results"] = (
            capo_glue.types.data_quality_rule_results._redact_sensitive(
                value["rule_results"]
            )
        )
    if "analyzer_results" in value:
        import capo_glue.types.data_quality_analyzer_results

        out["analyzer_results"] = (
            capo_glue.types.data_quality_analyzer_results._redact_sensitive(
                value["analyzer_results"]
            )
        )
    if "observations" in value:
        import capo_glue.types.data_quality_observations

        out["observations"] = (
            capo_glue.types.data_quality_observations._redact_sensitive(
                value["observations"]
            )
        )
    return out
