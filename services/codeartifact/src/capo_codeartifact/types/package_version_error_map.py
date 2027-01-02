"""Generated from Smithy shape ``com.amazonaws.codeartifact#PackageVersionErrorMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.package_version
    import capo_codeartifact.types.package_version_error

PackageVersionErrorMap: TypeAlias = dict[
    "capo_codeartifact.types.package_version.PackageVersion",
    "capo_codeartifact.types.package_version_error.PackageVersionError",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageVersionErrorMap:
    out: PackageVersionErrorMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_codeartifact.types.package_version_error

        out[key] = capo_codeartifact.types.package_version_error._deserialize_json(
            value
        )
    return out
