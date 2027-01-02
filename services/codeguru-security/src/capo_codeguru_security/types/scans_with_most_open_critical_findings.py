"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ScansWithMostOpenCriticalFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.scan_name_with_finding_num

ScansWithMostOpenCriticalFindings: TypeAlias = list[
    "capo_codeguru_security.types.scan_name_with_finding_num.ScanNameWithFindingNum"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScansWithMostOpenCriticalFindings:
    import capo_codeguru_security.types.scan_name_with_finding_num

    out: ScansWithMostOpenCriticalFindings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_security.types.scan_name_with_finding_num._deserialize_json(
                item
            )
        )
    return out
