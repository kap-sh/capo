"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ArtifactContent``."""

import base64
from typing import TypeAlias

"""<p>The bytes of a skill package ZIP archive, up to 5 MiB (5,242,880 bytes) before base64 encoding.</p>"""
ArtifactContent: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: ArtifactContent) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> ArtifactContent:
    return base64.b64decode(data)
