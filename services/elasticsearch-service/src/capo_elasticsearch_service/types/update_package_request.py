"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpdatePackageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.commit_message
    import capo_elasticsearch_service.types.package_description
    import capo_elasticsearch_service.types.package_id
    import capo_elasticsearch_service.types.package_source


class UpdatePackageRequest(TypedDict, closed=True):
    package_id: "capo_elasticsearch_service.types.package_id.PackageID"
    """<p>Unique identifier for the package.</p>"""
    package_source: "capo_elasticsearch_service.types.package_source.PackageSource"
    package_description: NotRequired[
        "capo_elasticsearch_service.types.package_description.PackageDescription"
    ]
    """<p>New description of the package.</p>"""
    commit_message: NotRequired[
        "capo_elasticsearch_service.types.commit_message.CommitMessage"
    ]
    """<p>An info message for the new version which will be shown as part of <code>GetPackageVersionHistoryResponse</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePackageRequest) -> dict:
    out: dict = {}
    out["PackageID"] = value["package_id"]
    import capo_elasticsearch_service.types.package_source

    out["PackageSource"] = (
        capo_elasticsearch_service.types.package_source._serialize_json(
            value["package_source"]
        )
    )
    if "package_description" in value:
        out["PackageDescription"] = value["package_description"]
    if "commit_message" in value:
        out["CommitMessage"] = value["commit_message"]
    return out
