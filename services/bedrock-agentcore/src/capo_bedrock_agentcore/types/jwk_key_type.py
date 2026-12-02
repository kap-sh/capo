"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#JwkKeyType``."""

from typing import Literal, TypeAlias, cast

"""<p>The JSON Web Key type.</p>"""
JwkKeyType: TypeAlias = Literal["EC",]


# --- restJson1 ser/de ---
def serialize_json(value: JwkKeyType) -> str:
    return value


def deserialize_json(data: str) -> JwkKeyType:
    return cast(JwkKeyType, data)
