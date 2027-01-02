"""Generated from Smithy shape ``com.amazonaws.amplify#DeleteWebhookResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplify.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplify.types.webhook


class DeleteWebhookResult(TypedDict, closed=True):
    webhook: "capo_amplify.types.webhook.Webhook"
    """<p>Describes a webhook that connects repository events to an Amplify app. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteWebhookResult:
    out: DeleteWebhookResult = {}  # type: ignore[typeddict-item]
    if data.get("webhook") is not None:
        import capo_amplify.types.webhook

        out["webhook"] = capo_amplify.types.webhook._deserialize_json(data["webhook"])
    else:
        raise DeserializationError("DeleteWebhookResult.webhook required")
    return out
