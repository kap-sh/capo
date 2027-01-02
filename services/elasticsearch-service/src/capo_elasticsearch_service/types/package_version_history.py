"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PackageVersionHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.commit_message
    import capo_elasticsearch_service.types.created_at
    import capo_elasticsearch_service.types.package_version


class PackageVersionHistory(TypedDict, closed=True):
    package_version: NotRequired[
        "capo_elasticsearch_service.types.package_version.PackageVersion"
    ]
    """<p>Version of the package.</p>"""
    commit_message: NotRequired[
        "capo_elasticsearch_service.types.commit_message.CommitMessage"
    ]
    """<p>A message associated with the version.</p>"""
    created_at: NotRequired["capo_elasticsearch_service.types.created_at.CreatedAt"]
    """<p>Timestamp which tells creation time of the package version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PackageVersionHistory:
    out: PackageVersionHistory = {}  # type: ignore[typeddict-item]
    if data.get("PackageVersion") is not None:
        out["package_version"] = data["PackageVersion"]
    if data.get("CommitMessage") is not None:
        out["commit_message"] = data["CommitMessage"]
    if data.get("CreatedAt") is not None:
        import capo_elasticsearch_service.types.created_at

        out["created_at"] = (
            capo_elasticsearch_service.types.created_at._deserialize_json(
                data["CreatedAt"]
            )
        )
    return out
