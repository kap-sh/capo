"""Generated from Smithy shape ``com.amazonaws.connect#OutboundStrategyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_first


class OutboundStrategyConfig(TypedDict, closed=True):
    agent_first: NotRequired["capo_connect.types.agent_first.AgentFirst"]
    """<p>The config of agent first outbound strategy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundStrategyConfig) -> dict:
    out: dict = {}
    if "agent_first" in value:
        import capo_connect.types.agent_first

        out["AgentFirst"] = capo_connect.types.agent_first._serialize_json(
            value["agent_first"]
        )
    return out


def _deserialize_json(data: dict) -> OutboundStrategyConfig:
    out: OutboundStrategyConfig = {}  # type: ignore[typeddict-item]
    if data.get("AgentFirst") is not None:
        import capo_connect.types.agent_first

        out["agent_first"] = capo_connect.types.agent_first._deserialize_json(
            data["AgentFirst"]
        )
    return out
