"""Generated from Smithy shape ``com.amazonaws.continuum#ExceptionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a policy exception, computed from expiresAt when the exception is read.</p>"""
ExceptionStatus: TypeAlias = Literal[
    "ACTIVE",
    "EXPIRED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ExceptionStatus) -> str:
    return value


def deserialize_json(data: str) -> ExceptionStatus:
    return cast(ExceptionStatus, data)
