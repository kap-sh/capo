"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_summary

PackageGroupSummaryList: TypeAlias = list[
    "capo_codeartifact.types.package_group_summary.PackageGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageGroupSummaryList:
    import capo_codeartifact.types.package_group_summary

    out: PackageGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeartifact.types.package_group_summary._deserialize_json(item)
        )
    return out
