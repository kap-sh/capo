"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#JwkEllipticCurve``."""

from typing import Literal, TypeAlias, cast

"""<p>The elliptic curve of a JSON Web Key.</p>"""
JwkEllipticCurve: TypeAlias = Literal[
    "P-256",
    "P-384",
    "P-521",
]


# --- restJson1 ser/de ---
def serialize_json(value: JwkEllipticCurve) -> str:
    return value


def deserialize_json(data: str) -> JwkEllipticCurve:
    return cast(JwkEllipticCurve, data)
