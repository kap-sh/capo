"""Generated from Smithy shape ``com.amazonaws.amplify#Webhooks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.webhook

Webhooks: TypeAlias = list["capo_amplify.types.webhook.Webhook"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Webhooks:
    import capo_amplify.types.webhook

    out: Webhooks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplify.types.webhook._deserialize_json(item))
    return out
