"""Generated from Smithy shape ``com.amazonaws.devopsagent#WebhooksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.webhook

WebhooksList: TypeAlias = list["capo_devops_agent.types.webhook.Webhook"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WebhooksList:
    import capo_devops_agent.types.webhook

    out: WebhooksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.webhook._deserialize_json(item))
    return out
