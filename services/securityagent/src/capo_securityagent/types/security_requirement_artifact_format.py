"""Generated from Smithy shape ``com.amazonaws.securityagent#SecurityRequirementArtifactFormat``."""

from typing import Literal, TypeAlias

SecurityRequirementArtifactFormat: TypeAlias = Literal[
    "MD",
    "PDF",
    "TXT",
    "DOCX",
    "DOC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityRequirementArtifactFormat) -> str:
    return value
