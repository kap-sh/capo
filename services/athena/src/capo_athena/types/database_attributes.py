"""Generated from Smithy shape ``com.amazonaws.athena#DatabaseAttributes``."""

from typing import Literal, TypeAlias

"""<p>A database property that can be requested in the <code>AttributesToGet</code> parameter of <code>ListDatabases</code>.</p>"""
DatabaseAttributes: TypeAlias = Literal["NAME",]


# --- restJson1 ser/de ---
def _serialize_json(value: DatabaseAttributes) -> str:
    return value
