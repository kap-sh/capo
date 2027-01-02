"""Generated from Smithy shape ``com.amazonaws.securityagent#WebhookAction``."""

from typing import Literal, TypeAlias

"""<p>The action to perform on an integration's webhook.</p>"""
WebhookAction: TypeAlias = Literal[
    "CREATE_IF_ABSENT",
    "ROTATE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WebhookAction) -> str:
    return value
