"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ScansWithMostOpenFindings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.scan_name_with_finding_num

ScansWithMostOpenFindings: TypeAlias = list[
    "capo_codeguru_security.types.scan_name_with_finding_num.ScanNameWithFindingNum"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScansWithMostOpenFindings:
    import capo_codeguru_security.types.scan_name_with_finding_num

    out: ScansWithMostOpenFindings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_security.types.scan_name_with_finding_num._deserialize_json(
                item
            )
        )
    return out
