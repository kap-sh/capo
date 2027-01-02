"""Generated from Smithy shape ``com.amazonaws.codeartifact#SuccessfulPackageVersionInfoMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_version
    import capo_codeartifact.types.successful_package_version_info

SuccessfulPackageVersionInfoMap: TypeAlias = dict[
    "capo_codeartifact.types.package_version.PackageVersion",
    "capo_codeartifact.types.successful_package_version_info.SuccessfulPackageVersionInfo",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulPackageVersionInfoMap:
    out: SuccessfulPackageVersionInfoMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_codeartifact.types.successful_package_version_info

        out[key] = (
            capo_codeartifact.types.successful_package_version_info._deserialize_json(
                value
            )
        )
    return out
