"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluatorStatistics``."""

from typing_extensions import NotRequired, TypedDict


class EvaluatorStatistics(TypedDict, closed=True):
    average_score: NotRequired["float"]
    """<p>The average score across all evaluated sessions for this evaluator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluatorStatistics:
    out: EvaluatorStatistics = {}  # type: ignore[typeddict-item]
    if data.get("averageScore") is not None:
        out["average_score"] = float(data["averageScore"])
    return out
