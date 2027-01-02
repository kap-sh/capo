"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TurnSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.agent_turn_specification
    import capo_lex_models_v2.types.user_turn_specification


class TurnSpecification(TypedDict, closed=True):
    agent_turn: NotRequired[
        "capo_lex_models_v2.types.agent_turn_specification.AgentTurnSpecification"
    ]
    """<p>Contains information about the agent messages in the turn.</p>"""
    user_turn: NotRequired[
        "capo_lex_models_v2.types.user_turn_specification.UserTurnSpecification"
    ]
    """<p>Contains information about the user messages in the turn.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TurnSpecification:
    out: TurnSpecification = {}  # type: ignore[typeddict-item]
    if data.get("agentTurn") is not None:
        import capo_lex_models_v2.types.agent_turn_specification

        out["agent_turn"] = (
            capo_lex_models_v2.types.agent_turn_specification._deserialize_json(
                data["agentTurn"]
            )
        )
    if data.get("userTurn") is not None:
        import capo_lex_models_v2.types.user_turn_specification

        out["user_turn"] = (
            capo_lex_models_v2.types.user_turn_specification._deserialize_json(
                data["userTurn"]
            )
        )
    return out
