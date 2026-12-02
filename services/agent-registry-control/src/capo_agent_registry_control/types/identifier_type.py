"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#IdentifierType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a publisher's identifier. <code>DOMAIN</code> is the only supported value.</p>"""
IdentifierType: TypeAlias = Literal["DOMAIN",]


# --- restJson1 ser/de ---
def serialize_json(value: IdentifierType) -> str:
    return value


def deserialize_json(data: str) -> IdentifierType:
    return cast(IdentifierType, data)
