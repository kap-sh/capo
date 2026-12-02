"""Generated from Smithy shape ``com.amazonaws.cloudextensions#RuntimeCredentials``."""

from typing_extensions import TypedDict


class RuntimeCredentials(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: RuntimeCredentials) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> RuntimeCredentials:
    out: RuntimeCredentials = {}  # type: ignore[typeddict-item]
    return out
