"""Generated from Smithy shape ``com.amazonaws.workdocs#ResponseItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.comment_metadata
    import capo_workdocs.types.document_metadata
    import capo_workdocs.types.document_version_metadata
    import capo_workdocs.types.folder_metadata
    import capo_workdocs.types.response_item_type
    import capo_workdocs.types.response_item_web_url


class ResponseItem(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_workdocs.types.response_item_type.ResponseItemType"
    ]
    """<p>The type of item being returned.</p>"""
    web_url: NotRequired["capo_workdocs.types.response_item_web_url.ResponseItemWebUrl"]
    """<p>The webUrl of the item being returned.</p>"""
    document_metadata: NotRequired[
        "capo_workdocs.types.document_metadata.DocumentMetadata"
    ]
    """<p>The document that matches the query.</p>"""
    folder_metadata: NotRequired["capo_workdocs.types.folder_metadata.FolderMetadata"]
    """<p>The folder that matches the query.</p>"""
    comment_metadata: NotRequired[
        "capo_workdocs.types.comment_metadata.CommentMetadata"
    ]
    """<p>The comment that matches the query.</p>"""
    document_version_metadata: NotRequired[
        "capo_workdocs.types.document_version_metadata.DocumentVersionMetadata"
    ]
    """<p>The document version that matches the metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResponseItem:
    out: ResponseItem = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_workdocs.types.response_item_type

        out["resource_type"] = capo_workdocs.types.response_item_type._deserialize_json(
            data["ResourceType"]
        )
    if data.get("WebUrl") is not None:
        out["web_url"] = data["WebUrl"]
    if data.get("DocumentMetadata") is not None:
        import capo_workdocs.types.document_metadata

        out["document_metadata"] = (
            capo_workdocs.types.document_metadata._deserialize_json(
                data["DocumentMetadata"]
            )
        )
    if data.get("FolderMetadata") is not None:
        import capo_workdocs.types.folder_metadata

        out["folder_metadata"] = capo_workdocs.types.folder_metadata._deserialize_json(
            data["FolderMetadata"]
        )
    if data.get("CommentMetadata") is not None:
        import capo_workdocs.types.comment_metadata

        out["comment_metadata"] = (
            capo_workdocs.types.comment_metadata._deserialize_json(
                data["CommentMetadata"]
            )
        )
    if data.get("DocumentVersionMetadata") is not None:
        import capo_workdocs.types.document_version_metadata

        out["document_version_metadata"] = (
            capo_workdocs.types.document_version_metadata._deserialize_json(
                data["DocumentVersionMetadata"]
            )
        )
    return out


def _redact_sensitive(value: ResponseItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "web_url" in value:
        out["web_url"] = "*** Sensitive Data Redacted ***"
    if "document_metadata" in value:
        import capo_workdocs.types.document_metadata

        out["document_metadata"] = (
            capo_workdocs.types.document_metadata._redact_sensitive(
                value["document_metadata"]
            )
        )
    if "folder_metadata" in value:
        import capo_workdocs.types.folder_metadata

        out["folder_metadata"] = capo_workdocs.types.folder_metadata._redact_sensitive(
            value["folder_metadata"]
        )
    if "comment_metadata" in value:
        import capo_workdocs.types.comment_metadata

        out["comment_metadata"] = (
            capo_workdocs.types.comment_metadata._redact_sensitive(
                value["comment_metadata"]
            )
        )
    if "document_version_metadata" in value:
        import capo_workdocs.types.document_version_metadata

        out["document_version_metadata"] = (
            capo_workdocs.types.document_version_metadata._redact_sensitive(
                value["document_version_metadata"]
            )
        )
    return out
