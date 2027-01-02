"""Generated from Smithy shape ``com.amazonaws.connect#RoutingCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.index
    import capo_connect.types.steps
    import capo_connect.types.timestamp


class RoutingCriteria(TypedDict, closed=True):
    steps: NotRequired["capo_connect.types.steps.Steps"]
    """<p>List of routing steps. When Connect Customer does not find an available agent meeting the requirements in a step for a given step duration, the routing criteria will move on to the next step sequentially until a join is completed with an agent. When all steps are exhausted, the contact will be offered to any agent in the queue.</p>"""
    activation_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp indicating when the routing criteria is set to active. A routing criteria is activated when contact is transferred to a queue. ActivationTimestamp will be set on routing criteria for contacts in agent queue even though Routing criteria is never activated for contacts in agent queue.</p>"""
    index: NotRequired["capo_connect.types.index.Index"]
    """<p>Information about the index of the routing criteria.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingCriteria:
    out: RoutingCriteria = {}  # type: ignore[typeddict-item]
    if data.get("Steps") is not None:
        import capo_connect.types.steps

        out["steps"] = capo_connect.types.steps._deserialize_json(data["Steps"])
    if data.get("ActivationTimestamp") is not None:
        import capo_connect.types.timestamp

        out["activation_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["ActivationTimestamp"]
        )
    if data.get("Index") is not None:
        out["index"] = data["Index"]
    return out
