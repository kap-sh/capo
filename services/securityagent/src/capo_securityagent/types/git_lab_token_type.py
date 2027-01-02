"""Generated from Smithy shape ``com.amazonaws.securityagent#GitLabTokenType``."""

from typing import Literal, TypeAlias

"""<p>The type of GitLab access token.</p>"""
GitLabTokenType: TypeAlias = Literal[
    "PERSONAL",
    "GROUP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GitLabTokenType) -> str:
    return value
