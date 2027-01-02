"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ModuleVersionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>A version is CREATING while it is validated, then ACTIVE or CREATE_FAILED. An ACTIVE version becomes DEPRECATED at the time its vendor schedules.</p>"""
ModuleVersionStatus: TypeAlias = Literal[
    "CREATING",
    "CREATE_FAILED",
    "ACTIVE",
    "DEPRECATED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ModuleVersionStatus) -> str:
    return value


def _deserialize_json(data: str) -> ModuleVersionStatus:
    return cast(ModuleVersionStatus, data)
