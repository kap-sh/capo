"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentManagerSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.payment_manager_summary

PaymentManagerSummaries: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.payment_manager_summary.PaymentManagerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PaymentManagerSummaries:
    import capo_bedrock_agentcore_control.types.payment_manager_summary

    out: PaymentManagerSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.payment_manager_summary._deserialize_json(
                item
            )
        )
    return out
