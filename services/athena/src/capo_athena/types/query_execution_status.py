"""Generated from Smithy shape ``com.amazonaws.athena#QueryExecutionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.athena_error
    import capo_athena.types.date
    import capo_athena.types.query_execution_state
    import capo_athena.types.string


class QueryExecutionStatus(TypedDict, closed=True):
    state: NotRequired["capo_athena.types.query_execution_state.QueryExecutionState"]
    """<p>The state of query execution. <code>QUEUED</code> indicates that the query has been submitted to the service, and Athena will execute the query as soon as resources are available. <code>RUNNING</code> indicates that the query is in execution phase. <code>SUCCEEDED</code> indicates that the query completed without errors. <code>FAILED</code> indicates that the query experienced an error and did not complete processing. <code>CANCELLED</code> indicates that a user input interrupted query execution.</p> <note> <p>For queries that experience certain transient errors, the state transitions from <code>RUNNING</code> back to <code>QUEUED</code>. The <code>FAILED</code> state is always terminal with no automatic retry. </p> </note>"""
    state_change_reason: NotRequired["capo_athena.types.string.String"]
    """<p>Further detail about the status of the query.</p>"""
    submission_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The date and time that the query was submitted.</p>"""
    completion_date_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The date and time that the query completed.</p>"""
    athena_error: NotRequired["capo_athena.types.athena_error.AthenaError"]
    """<p>Provides information about an Athena query error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QueryExecutionStatus:
    out: QueryExecutionStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_athena.types.query_execution_state

        out["state"] = capo_athena.types.query_execution_state._deserialize_json(
            data["State"]
        )
    if data.get("StateChangeReason") is not None:
        out["state_change_reason"] = data["StateChangeReason"]
    if data.get("SubmissionDateTime") is not None:
        import capo_athena.types.date

        out["submission_date_time"] = capo_athena.types.date._deserialize_json(
            data["SubmissionDateTime"]
        )
    if data.get("CompletionDateTime") is not None:
        import capo_athena.types.date

        out["completion_date_time"] = capo_athena.types.date._deserialize_json(
            data["CompletionDateTime"]
        )
    if data.get("AthenaError") is not None:
        import capo_athena.types.athena_error

        out["athena_error"] = capo_athena.types.athena_error._deserialize_json(
            data["AthenaError"]
        )
    return out
