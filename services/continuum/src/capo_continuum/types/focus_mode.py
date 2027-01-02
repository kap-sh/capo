"""Generated from Smithy shape ``com.amazonaws.continuum#FocusMode``."""

from typing import Literal, TypeAlias, cast

"""Policy governing which findings Continuum pursues. This selects promotion scope, not finding visibility. In FOCUSED a finding that is not pursued is still created and still readable through GetCodeFinding and ListCodeFindings, reporting the severity its producer assigned, with status NOT_PURSUED. Continuum does not create an issue for it, so no exploitability validation, severity scoring or remediation runs. The policy is applied once, when a finding is created, using the environment's focus mode at that moment and the severity reported on the finding. It is never reapplied to existing findings: a finding not pursued under FOCUSED is not pursued later after a change to COMPREHENSIVE, and a finding waiting for a successful build follows the focus mode in force when it was created. A change affects only findings created after it."""
FocusMode: TypeAlias = Literal[
    "COMPREHENSIVE",
    "FOCUSED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FocusMode) -> str:
    return value


def _deserialize_json(data: str) -> FocusMode:
    return cast(FocusMode, data)
