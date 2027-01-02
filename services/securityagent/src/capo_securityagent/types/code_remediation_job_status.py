"""Generated from Smithy shape ``com.amazonaws.securityagent#CodeRemediationJobStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Code remediation status for a particular repository.</p>"""
CodeRemediationJobStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
    "NO_CHANGE_REQUIRED",
    "UNKNOWN",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CodeRemediationJobStatus:
    return cast(CodeRemediationJobStatus, data)
