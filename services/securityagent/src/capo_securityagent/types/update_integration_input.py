"""Generated from Smithy shape ``com.amazonaws.securityagent#UpdateIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.integration_id
    import capo_securityagent.types.webhook_action


class UpdateIntegrationInput(TypedDict, closed=True):
    integration_id: "capo_securityagent.types.integration_id.IntegrationId"
    """<p>The ID of the integration whose webhook you want to create or rotate.</p>"""
    webhook_action: "capo_securityagent.types.webhook_action.WebhookAction"
    """<p>The action to perform on the integration's webhook.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIntegrationInput) -> dict:
    out: dict = {}
    out["integrationId"] = value["integration_id"]
    import capo_securityagent.types.webhook_action

    out["webhookAction"] = capo_securityagent.types.webhook_action._serialize_json(
        value["webhook_action"]
    )
    return out
