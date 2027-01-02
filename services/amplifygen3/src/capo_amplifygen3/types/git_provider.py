"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitProvider``."""

from typing import Literal, TypeAlias, cast

"""<p>The Git provider. Supported providers are GitHub and GitLab.</p>"""
GitProvider: TypeAlias = Literal[
    "GITHUB",
    "GITLAB",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GitProvider) -> str:
    return value


def _deserialize_json(data: str) -> GitProvider:
    return cast(GitProvider, data)
