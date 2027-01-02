"""Generated from Smithy shape ``com.amazonaws.continuum#GitLabTargetType``."""

from typing import Literal, TypeAlias, cast

"""<p>Whether a GitLab integration targets an entire group or a single project.</p>"""
GitLabTargetType: TypeAlias = Literal[
    "GROUP",
    "PROJECT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GitLabTargetType) -> str:
    return value


def _deserialize_json(data: str) -> GitLabTargetType:
    return cast(GitLabTargetType, data)
