"""Generated from Smithy shape ``com.amazonaws.codeartifact#CopyPackageVersionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_version_error_map
    import capo_codeartifact.types.successful_package_version_info_map


class CopyPackageVersionsResult(TypedDict, closed=True):
    successful_versions: NotRequired[
        "capo_codeartifact.types.successful_package_version_info_map.SuccessfulPackageVersionInfoMap"
    ]
    """<p> A list of the package versions that were successfully copied to your repository. </p>"""
    failed_versions: NotRequired[
        "capo_codeartifact.types.package_version_error_map.PackageVersionErrorMap"
    ]
    """<p> A map of package versions that failed to copy and their error codes. The possible error codes are in the <code>PackageVersionError</code> data type. They are: </p> <ul> <li> <p> <code>ALREADY_EXISTS</code> </p> </li> <li> <p> <code>MISMATCHED_REVISION</code> </p> </li> <li> <p> <code>MISMATCHED_STATUS</code> </p> </li> <li> <p> <code>NOT_ALLOWED</code> </p> </li> <li> <p> <code>NOT_FOUND</code> </p> </li> <li> <p> <code>SKIPPED</code> </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CopyPackageVersionsResult:
    out: CopyPackageVersionsResult = {}  # type: ignore[typeddict-item]
    if data.get("successfulVersions") is not None:
        import capo_codeartifact.types.successful_package_version_info_map

        out["successful_versions"] = (
            capo_codeartifact.types.successful_package_version_info_map._deserialize_json(
                data["successfulVersions"]
            )
        )
    if data.get("failedVersions") is not None:
        import capo_codeartifact.types.package_version_error_map

        out["failed_versions"] = (
            capo_codeartifact.types.package_version_error_map._deserialize_json(
                data["failedVersions"]
            )
        )
    return out
