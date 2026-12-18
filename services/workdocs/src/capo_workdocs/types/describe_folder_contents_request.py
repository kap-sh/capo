"""Generated from Smithy shape ``com.amazonaws.workdocs#DescribeFolderContentsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.authentication_header_type
    import capo_workdocs.types.field_names_type
    import capo_workdocs.types.folder_content_type
    import capo_workdocs.types.limit_type
    import capo_workdocs.types.order_type
    import capo_workdocs.types.page_marker_type
    import capo_workdocs.types.resource_id_type
    import capo_workdocs.types.resource_sort_type


class DescribeFolderContentsRequest(TypedDict, closed=True):
    authentication_token: NotRequired[
        "capo_workdocs.types.authentication_header_type.AuthenticationHeaderType"
    ]
    """<p>Amazon WorkDocs authentication token. Not required when using Amazon Web Services administrator credentials to access the API.</p>"""
    folder_id: "capo_workdocs.types.resource_id_type.ResourceIdType"
    """<p>The ID of the folder.</p>"""
    sort: NotRequired["capo_workdocs.types.resource_sort_type.ResourceSortType"]
    """<p>The sorting criteria.</p>"""
    order: NotRequired["capo_workdocs.types.order_type.OrderType"]
    """<p>The order for the contents of the folder.</p>"""
    limit: NotRequired["capo_workdocs.types.limit_type.LimitType"]
    """<p>The maximum number of items to return with this call.</p>"""
    marker: NotRequired["capo_workdocs.types.page_marker_type.PageMarkerType"]
    """<p>The marker for the next set of results. This marker was received from a previous call.</p>"""
    type: NotRequired["capo_workdocs.types.folder_content_type.FolderContentType"]
    """<p>The type of items.</p>"""
    include: NotRequired["capo_workdocs.types.field_names_type.FieldNamesType"]
    """<p>The contents to include. Specify "INITIALIZED" to include initialized documents.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeFolderContentsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeFolderContentsRequest:
    out: DescribeFolderContentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("FolderId") is not None:
        out["folder_id"] = data["FolderId"]
    else:
        out["folder_id"] = ""
    if data.get("Sort") is not None:
        import capo_workdocs.types.resource_sort_type

        out["sort"] = capo_workdocs.types.resource_sort_type.deserialize_json(
            data["Sort"]
        )
    if data.get("Order") is not None:
        import capo_workdocs.types.order_type

        out["order"] = capo_workdocs.types.order_type.deserialize_json(data["Order"])
    if data.get("Limit") is not None:
        out["limit"] = data["Limit"]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("Type") is not None:
        import capo_workdocs.types.folder_content_type

        out["type"] = capo_workdocs.types.folder_content_type.deserialize_json(
            data["Type"]
        )
    if data.get("Include") is not None:
        out["include"] = data["Include"]
    return out


def redact_sensitive(value: DescribeFolderContentsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication_token" in value:
        out["authentication_token"] = "*** Sensitive Data Redacted ***"
    return out
