"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_version_summary

PackageVersionSummaryList: TypeAlias = list[
    "capo_codeartifact.types.package_version_summary.PackageVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PackageVersionSummaryList:
    import capo_codeartifact.types.package_version_summary

    out: PackageVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeartifact.types.package_version_summary._deserialize_json(item)
        )
    return out
