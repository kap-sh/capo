"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#QuickAgentSourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.date_timestamp


class QuickAgentSourceDetails(TypedDict, closed=True):
    created_at: NotRequired[
        "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    ]
    """<p>The timestamp when you created the agent in Amazon Quick. This differs from the creation time of the registry record.</p>"""
    updated_at: NotRequired[
        "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    ]
    """<p>The timestamp when you last updated the agent in Amazon Quick. This differs from the last update time of the registry record.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuickAgentSourceDetails) -> dict:
    out: dict = {}
    if "created_at" in value:
        import capo_agent_registry_control.types.date_timestamp

        out["createdAt"] = (
            capo_agent_registry_control.types.date_timestamp._serialize_json(
                value["created_at"]
            )
        )
    if "updated_at" in value:
        import capo_agent_registry_control.types.date_timestamp

        out["updatedAt"] = (
            capo_agent_registry_control.types.date_timestamp._serialize_json(
                value["updated_at"]
            )
        )
    return out


def _deserialize_json(data: dict) -> QuickAgentSourceDetails:
    out: QuickAgentSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("createdAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["created_at"] = (
            capo_agent_registry_control.types.date_timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["updated_at"] = (
            capo_agent_registry_control.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
