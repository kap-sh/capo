"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#GetPackageVersionHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.package_id
    import capo_elasticsearch_service.types.package_version_history_list
    import capo_elasticsearch_service.types.string


class GetPackageVersionHistoryResponse(TypedDict, closed=True):
    package_id: NotRequired["capo_elasticsearch_service.types.package_id.PackageID"]
    package_version_history_list: NotRequired[
        "capo_elasticsearch_service.types.package_version_history_list.PackageVersionHistoryList"
    ]
    """<p>List of <code>PackageVersionHistory</code> objects.</p>"""
    next_token: NotRequired["capo_elasticsearch_service.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPackageVersionHistoryResponse:
    out: GetPackageVersionHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageID") is not None:
        out["package_id"] = data["PackageID"]
    if data.get("PackageVersionHistoryList") is not None:
        import capo_elasticsearch_service.types.package_version_history_list

        out["package_version_history_list"] = (
            capo_elasticsearch_service.types.package_version_history_list._deserialize_json(
                data["PackageVersionHistoryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
