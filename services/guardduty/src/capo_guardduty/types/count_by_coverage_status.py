"""Generated from Smithy shape ``com.amazonaws.guardduty#CountByCoverageStatus``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_status
    import capo_guardduty.types.long

CountByCoverageStatus: TypeAlias = dict[
    "capo_guardduty.types.coverage_status.CoverageStatus",
    "capo_guardduty.types.long.Long",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CountByCoverageStatus:
    out: CountByCoverageStatus = {}
    for key, value in data.items():
        import capo_guardduty.types.coverage_status

        if value is None:
            continue
        out[capo_guardduty.types.coverage_status._deserialize_json(key)] = value
    return out
