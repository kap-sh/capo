"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#JwkKeyType``."""

from typing import Literal, TypeAlias

"""<p>The JSON Web Key type.</p>"""
JwkKeyType: TypeAlias = Literal["EC",]


# --- restJson1 ser/de ---
def _serialize_json(value: JwkKeyType) -> str:
    return value
