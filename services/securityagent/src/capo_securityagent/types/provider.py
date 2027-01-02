"""Generated from Smithy shape ``com.amazonaws.securityagent#Provider``."""

from typing import Literal, TypeAlias, cast

"""<p>Third-party provider type.</p>"""
Provider: TypeAlias = Literal[
    "GITHUB",
    "GITLAB",
    "BITBUCKET",
    "CONFLUENCE",
    "AZURE_DEVOPS",
    "JIRA",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Provider) -> str:
    return value


def _deserialize_json(data: str) -> Provider:
    return cast(Provider, data)
