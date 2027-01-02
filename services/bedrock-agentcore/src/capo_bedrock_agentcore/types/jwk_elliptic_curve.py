"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#JwkEllipticCurve``."""

from typing import Literal, TypeAlias

"""<p>The elliptic curve of a JSON Web Key.</p>"""
JwkEllipticCurve: TypeAlias = Literal[
    "P-256",
    "P-384",
    "P-521",
]


# --- restJson1 ser/de ---
def _serialize_json(value: JwkEllipticCurve) -> str:
    return value
