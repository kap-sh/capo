"""Generated from Smithy shape ``com.amazonaws.detective#CreateGraphResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.graph_arn


class CreateGraphResponse(TypedDict, closed=True):
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The ARN of the new behavior graph.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateGraphResponse:
    out: CreateGraphResponse = {}  # type: ignore[typeddict-item]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    return out
