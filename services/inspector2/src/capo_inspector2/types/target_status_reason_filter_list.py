"""Generated from Smithy shape ``com.amazonaws.inspector2#TargetStatusReasonFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.cis_target_status_reason_filter

TargetStatusReasonFilterList: TypeAlias = list[
    "capo_inspector2.types.cis_target_status_reason_filter.CisTargetStatusReasonFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetStatusReasonFilterList) -> list:
    import capo_inspector2.types.cis_target_status_reason_filter

    out: list = []
    for item in value:
        out.append(
            capo_inspector2.types.cis_target_status_reason_filter._serialize_json(item)
        )
    return out
