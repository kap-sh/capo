"""Generated from Smithy shape ``com.amazonaws.codeartifact#SuccessfulPackageVersionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_version_status
    import capo_codeartifact.types.string


class SuccessfulPackageVersionInfo(TypedDict, closed=True):
    revision: NotRequired["capo_codeartifact.types.string.String"]
    """<p> The revision of a package version. </p>"""
    status: NotRequired[
        "capo_codeartifact.types.package_version_status.PackageVersionStatus"
    ]
    """<p> The status of a package version. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulPackageVersionInfo:
    out: SuccessfulPackageVersionInfo = {}  # type: ignore[typeddict-item]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("status") is not None:
        import capo_codeartifact.types.package_version_status

        out["status"] = (
            capo_codeartifact.types.package_version_status._deserialize_json(
                data["status"]
            )
        )
    return out
