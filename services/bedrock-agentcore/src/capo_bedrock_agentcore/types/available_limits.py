"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AvailableLimits``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.amount
    import capo_bedrock_agentcore.types.date_timestamp


class AvailableLimits(TypedDict, closed=True):
    available_spend_amount: NotRequired["capo_bedrock_agentcore.types.amount.Amount"]
    """<p>The remaining available amount that can be spent.</p>"""
    updated_at: NotRequired["capo_bedrock_agentcore.types.date_timestamp.DateTimestamp"]
    """<p>The timestamp when the available limits were last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AvailableLimits:
    out: AvailableLimits = {}  # type: ignore[typeddict-item]
    if data.get("availableSpendAmount") is not None:
        import capo_bedrock_agentcore.types.amount

        out["available_spend_amount"] = (
            capo_bedrock_agentcore.types.amount._deserialize_json(
                data["availableSpendAmount"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore.types.date_timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
