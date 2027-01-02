"""Generated from Smithy shape ``com.amazonaws.continuum#CodeSourceRepositoryProvider``."""

from typing import Literal, TypeAlias, cast

"""The provider that supplied the historical code source."""
CodeSourceRepositoryProvider: TypeAlias = Literal[
    "GITHUB",
    "GITLAB",
    "S3",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CodeSourceRepositoryProvider:
    return cast(CodeSourceRepositoryProvider, data)
