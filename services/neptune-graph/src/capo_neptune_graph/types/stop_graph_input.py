"""Generated from Smithy shape ``com.amazonaws.neptunegraph#StopGraphInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_identifier


class StopGraphInput(TypedDict, closed=True):
    graph_identifier: "capo_neptune_graph.types.graph_identifier.GraphIdentifier"
    """<p>The unique identifier of the Neptune Analytics graph.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopGraphInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopGraphInput:
    out: StopGraphInput = {}  # type: ignore[typeddict-item]
    if data.get("graphIdentifier") is not None:
        out["graph_identifier"] = data["graphIdentifier"]
    else:
        out["graph_identifier"] = ""
    return out
