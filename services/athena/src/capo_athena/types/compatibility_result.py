"""Generated from Smithy shape ``com.amazonaws.athena#CompatibilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.compatibility_confidence
    import capo_athena.types.compatibility_id
    import capo_athena.types.compatibility_status
    import capo_athena.types.compatibility_summary_string
    import capo_athena.types.query_execution_id
    import capo_athena.types.query_string
    import capo_athena.types.target_query_attempts_list


class CompatibilityResult(TypedDict, closed=True):
    id: NotRequired["capo_athena.types.compatibility_id.CompatibilityId"]
    """<p>The unique ID of the translation.</p>"""
    target_query: NotRequired["capo_athena.types.query_string.QueryString"]
    """<p>The translated query string for DuckDB.</p>"""
    status: NotRequired["capo_athena.types.compatibility_status.CompatibilityStatus"]
    """<p>The status of the translation, and of the validation if one was run. Valid values are <code>SUCCEEDED</code> and <code>FAILED</code>.</p>"""
    confidence: NotRequired[
        "capo_athena.types.compatibility_confidence.CompatibilityConfidence"
    ]
    """<p>The confidence that the translated query is equivalent to the original query. Valid values are <code>NO_TRANSLATION_NEEDED</code>, <code>TRANSLATED_TO_TARGET_DIALECT</code>, and <code>TRANSLATION_NEEDS_HUMAN_REVIEW</code>.</p>"""
    source_query_execution_id: NotRequired[
        "capo_athena.types.query_execution_id.QueryExecutionId"
    ]
    """<p>The ID of a previous query execution whose translation result was reused for this query, if any.</p>"""
    target_query_execution_id: NotRequired[
        "capo_athena.types.query_execution_id.QueryExecutionId"
    ]
    """<p>The ID of the query execution that ran the translated query on DuckDB for validation.</p>"""
    target_query_execution_attempts: NotRequired[
        "capo_athena.types.target_query_attempts_list.TargetQueryAttemptsList"
    ]
    """<p>The IDs of all query executions that were attempted to validate the translated query on DuckDB. Present only when the translated query was validated.</p>"""
    result_summary: NotRequired[
        "capo_athena.types.compatibility_summary_string.CompatibilitySummaryString"
    ]
    """<p>A JSON-formatted summary of the validation, including execution and data validation checks, the checks that passed and failed, and the execution times of the original and translated queries.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CompatibilityResult) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "target_query" in value:
        out["TargetQuery"] = value["target_query"]
    if "status" in value:
        import capo_athena.types.compatibility_status

        out["Status"] = capo_athena.types.compatibility_status.serialize_json(
            value["status"]
        )
    if "confidence" in value:
        import capo_athena.types.compatibility_confidence

        out["Confidence"] = capo_athena.types.compatibility_confidence.serialize_json(
            value["confidence"]
        )
    if "source_query_execution_id" in value:
        out["SourceQueryExecutionId"] = value["source_query_execution_id"]
    if "target_query_execution_id" in value:
        out["TargetQueryExecutionId"] = value["target_query_execution_id"]
    if "target_query_execution_attempts" in value:
        import capo_athena.types.target_query_attempts_list

        out["TargetQueryExecutionAttempts"] = (
            capo_athena.types.target_query_attempts_list.serialize_json(
                value["target_query_execution_attempts"]
            )
        )
    if "result_summary" in value:
        out["ResultSummary"] = value["result_summary"]
    return out


def deserialize_json(data: dict) -> CompatibilityResult:
    out: CompatibilityResult = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("TargetQuery") is not None:
        out["target_query"] = data["TargetQuery"]
    if data.get("Status") is not None:
        import capo_athena.types.compatibility_status

        out["status"] = capo_athena.types.compatibility_status.deserialize_json(
            data["Status"]
        )
    if data.get("Confidence") is not None:
        import capo_athena.types.compatibility_confidence

        out["confidence"] = capo_athena.types.compatibility_confidence.deserialize_json(
            data["Confidence"]
        )
    if data.get("SourceQueryExecutionId") is not None:
        out["source_query_execution_id"] = data["SourceQueryExecutionId"]
    if data.get("TargetQueryExecutionId") is not None:
        out["target_query_execution_id"] = data["TargetQueryExecutionId"]
    if data.get("TargetQueryExecutionAttempts") is not None:
        import capo_athena.types.target_query_attempts_list

        out["target_query_execution_attempts"] = (
            capo_athena.types.target_query_attempts_list.deserialize_json(
                data["TargetQueryExecutionAttempts"]
            )
        )
    if data.get("ResultSummary") is not None:
        out["result_summary"] = data["ResultSummary"]
    return out
