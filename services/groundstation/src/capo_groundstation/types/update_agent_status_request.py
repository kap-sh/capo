"""Generated from Smithy shape ``com.amazonaws.groundstation#UpdateAgentStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.aggregate_status
    import capo_groundstation.types.component_status_list
    import capo_groundstation.types.uuid


class UpdateAgentStatusRequest(TypedDict, closed=True):
    agent_id: "capo_groundstation.types.uuid.Uuid"
    """<p>UUID of agent to update.</p>"""
    task_id: "capo_groundstation.types.uuid.Uuid"
    """<p>GUID of agent task.</p>"""
    aggregate_status: "capo_groundstation.types.aggregate_status.AggregateStatus"
    """<p>Aggregate status for agent.</p>"""
    component_statuses: (
        "capo_groundstation.types.component_status_list.ComponentStatusList"
    )
    """<p>List of component statuses for agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentStatusRequest) -> dict:
    out: dict = {}
    out["taskId"] = value["task_id"]
    import capo_groundstation.types.aggregate_status

    out["aggregateStatus"] = capo_groundstation.types.aggregate_status._serialize_json(
        value["aggregate_status"]
    )
    import capo_groundstation.types.component_status_list

    out["componentStatuses"] = (
        capo_groundstation.types.component_status_list._serialize_json(
            value["component_statuses"]
        )
    )
    return out
