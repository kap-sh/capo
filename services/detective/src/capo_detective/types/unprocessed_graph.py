"""Generated from Smithy shape ``com.amazonaws.detective#UnprocessedGraph``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.graph_arn
    import capo_detective.types.unprocessed_reason


class UnprocessedGraph(TypedDict, closed=True):
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The ARN of the organization behavior graph.</p>"""
    reason: NotRequired["capo_detective.types.unprocessed_reason.UnprocessedReason"]
    """<p>The reason data source package information could not be processed for a behavior graph.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedGraph:
    out: UnprocessedGraph = {}  # type: ignore[typeddict-item]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    return out
