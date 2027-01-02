"""Generated from Smithy shape ``com.amazonaws.ssm#ListDocumentMetadataHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.document_author
    import capo_ssm.types.document_metadata_response_info
    import capo_ssm.types.document_name
    import capo_ssm.types.document_version
    import capo_ssm.types.next_token


class ListDocumentMetadataHistoryResponse(TypedDict, closed=True):
    name: NotRequired["capo_ssm.types.document_name.DocumentName"]
    """<p>The name of the change template.</p>"""
    document_version: NotRequired["capo_ssm.types.document_version.DocumentVersion"]
    """<p>The version of the change template.</p>"""
    author: NotRequired["capo_ssm.types.document_author.DocumentAuthor"]
    """<p>The user ID of the person in the organization who requested the review of the change template.</p>"""
    metadata: NotRequired[
        "capo_ssm.types.document_metadata_response_info.DocumentMetadataResponseInfo"
    ]
    """<p>Information about the response to the change template approval request.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDocumentMetadataHistoryResponse:
    out: ListDocumentMetadataHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("DocumentVersion") is not None:
        out["document_version"] = data["DocumentVersion"]
    if data.get("Author") is not None:
        out["author"] = data["Author"]
    if data.get("Metadata") is not None:
        import capo_ssm.types.document_metadata_response_info

        out["metadata"] = (
            capo_ssm.types.document_metadata_response_info._deserialize_aws_json_1_1(
                data["Metadata"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
