"""Generated from Smithy shape ``com.amazonaws.athena#DatabaseAttributes``."""

from typing import Literal, TypeAlias, cast

"""<p>A database property that can be requested in the <code>AttributesToGet</code> parameter of <code>ListDatabases</code>.</p>"""
DatabaseAttributes: TypeAlias = Literal["NAME",]


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseAttributes) -> str:
    return value


def deserialize_json(data: str) -> DatabaseAttributes:
    return cast(DatabaseAttributes, data)
