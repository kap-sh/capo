"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ArtifactsPersistenceStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a pipeline execution's retained artifacts.</p>"""
ArtifactsPersistenceStatus: TypeAlias = Literal[
    "AVAILABLE",
    "DELETING",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ArtifactsPersistenceStatus) -> str:
    return value


def deserialize_json(data: str) -> ArtifactsPersistenceStatus:
    return cast(ArtifactsPersistenceStatus, data)
