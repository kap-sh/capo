"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetPaymentManagerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.payment_manager_id


class GetPaymentManagerRequest(TypedDict, closed=True):
    payment_manager_id: (
        "capo_bedrock_agentcore_control.types.payment_manager_id.PaymentManagerId"
    )
    """<p>The unique identifier of the payment manager to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPaymentManagerRequest) -> dict:
    out: dict = {}
    return out
