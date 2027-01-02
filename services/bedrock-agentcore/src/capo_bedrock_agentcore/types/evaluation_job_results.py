"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationJobResults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.evaluator_summary_list


class EvaluationJobResults(TypedDict, closed=True):
    number_of_sessions_completed: NotRequired["int"]
    """<p>The number of sessions that have been successfully evaluated.</p>"""
    number_of_sessions_in_progress: NotRequired["int"]
    """<p>The number of sessions currently being evaluated.</p>"""
    number_of_sessions_failed: NotRequired["int"]
    """<p>The number of sessions that failed evaluation.</p>"""
    total_number_of_sessions: NotRequired["int"]
    """<p>The total number of sessions included in the batch evaluation.</p>"""
    number_of_sessions_ignored: NotRequired["int"]
    """<p>The number of sessions that were ignored during evaluation.</p>"""
    evaluator_summaries: NotRequired[
        "capo_bedrock_agentcore.types.evaluator_summary_list.EvaluatorSummaryList"
    ]
    """<p>A list of per-evaluator summary statistics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationJobResults:
    out: EvaluationJobResults = {}  # type: ignore[typeddict-item]
    if data.get("numberOfSessionsCompleted") is not None:
        out["number_of_sessions_completed"] = data["numberOfSessionsCompleted"]
    if data.get("numberOfSessionsInProgress") is not None:
        out["number_of_sessions_in_progress"] = data["numberOfSessionsInProgress"]
    if data.get("numberOfSessionsFailed") is not None:
        out["number_of_sessions_failed"] = data["numberOfSessionsFailed"]
    if data.get("totalNumberOfSessions") is not None:
        out["total_number_of_sessions"] = data["totalNumberOfSessions"]
    if data.get("numberOfSessionsIgnored") is not None:
        out["number_of_sessions_ignored"] = data["numberOfSessionsIgnored"]
    if data.get("evaluatorSummaries") is not None:
        import capo_bedrock_agentcore.types.evaluator_summary_list

        out["evaluator_summaries"] = (
            capo_bedrock_agentcore.types.evaluator_summary_list._deserialize_json(
                data["evaluatorSummaries"]
            )
        )
    return out
