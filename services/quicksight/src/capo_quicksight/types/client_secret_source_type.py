"""Generated from Smithy shape ``com.amazonaws.quicksight#ClientSecretSourceType``."""

from typing import Literal, TypeAlias

"""<p>The source of a client secret. The only valid value is <code>IDP_PROVIDED</code>: Your IdP issued the secret value, and you store it in Amazon Web Services Secrets Manager.</p>"""
ClientSecretSourceType: TypeAlias = Literal["IDP_PROVIDED",]


# --- restJson1 ser/de ---
def _serialize_json(value: ClientSecretSourceType) -> str:
    return value
