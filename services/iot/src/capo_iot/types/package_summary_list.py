"""Generated from Smithy shape ``com.amazonaws.iot#PackageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.package_summary

PackageSummaryList: TypeAlias = list["capo_iot.types.package_summary.PackageSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageSummaryList:
    import capo_iot.types.package_summary

    out: PackageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.package_summary._deserialize_json(item))
    return out
