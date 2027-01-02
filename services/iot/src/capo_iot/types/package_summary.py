"""Generated from Smithy shape ``com.amazonaws.iot#PackageSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.creation_date
    import capo_iot.types.last_modified_date
    import capo_iot.types.package_name
    import capo_iot.types.version_name


class PackageSummary(TypedDict, closed=True):
    package_name: NotRequired["capo_iot.types.package_name.PackageName"]
    """<p>The name for the target software package.</p>"""
    default_version_name: NotRequired["capo_iot.types.version_name.VersionName"]
    """<p>The name of the default package version.</p>"""
    creation_date: NotRequired["capo_iot.types.creation_date.CreationDate"]
    """<p>The date that the package was created.</p>"""
    last_modified_date: NotRequired[
        "capo_iot.types.last_modified_date.LastModifiedDate"
    ]
    """<p>The date that the package was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageSummary:
    out: PackageSummary = {}  # type: ignore[typeddict-item]
    if data.get("packageName") is not None:
        out["package_name"] = data["packageName"]
    if data.get("defaultVersionName") is not None:
        out["default_version_name"] = data["defaultVersionName"]
    if data.get("creationDate") is not None:
        import capo_iot.types.creation_date

        out["creation_date"] = capo_iot.types.creation_date._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.last_modified_date

        out["last_modified_date"] = capo_iot.types.last_modified_date._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
