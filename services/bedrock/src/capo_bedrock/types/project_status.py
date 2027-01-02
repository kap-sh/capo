"""Generated from Smithy shape ``com.amazonaws.bedrock#ProjectStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a project. An <code>archived</code> project rejects new inference requests and mutations; its stored data remains readable until it expires. There is no delete: archive is the terminal state.</p>"""
ProjectStatus: TypeAlias = Literal[
    "active",
    "archived",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectStatus) -> str:
    return value


def _deserialize_json(data: str) -> ProjectStatus:
    return cast(ProjectStatus, data)
