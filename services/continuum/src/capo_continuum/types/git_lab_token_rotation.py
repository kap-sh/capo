"""Generated from Smithy shape ``com.amazonaws.continuum#GitLabTokenRotation``."""

from typing import Literal, TypeAlias, cast

"""<p>How a GitLab integration's access token is rotated.</p>"""
GitLabTokenRotation: TypeAlias = Literal[
    "AUTOMATIC",
    "NONE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GitLabTokenRotation:
    return cast(GitLabTokenRotation, data)
