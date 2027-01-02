"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetRetrieverResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.retriever_arn
    import capo_qbusiness.types.retriever_configuration
    import capo_qbusiness.types.retriever_id
    import capo_qbusiness.types.retriever_name
    import capo_qbusiness.types.retriever_status
    import capo_qbusiness.types.retriever_type
    import capo_qbusiness.types.role_arn
    import capo_qbusiness.types.timestamp


class GetRetrieverResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_qbusiness.types.application_id.ApplicationId"]
    """<p>The identifier of the Amazon Q Business application using the retriever. </p>"""
    retriever_id: NotRequired["capo_qbusiness.types.retriever_id.RetrieverId"]
    """<p>The identifier of the retriever.</p>"""
    retriever_arn: NotRequired["capo_qbusiness.types.retriever_arn.RetrieverArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role associated with the retriever.</p>"""
    type: NotRequired["capo_qbusiness.types.retriever_type.RetrieverType"]
    """<p>The type of the retriever.</p>"""
    status: NotRequired["capo_qbusiness.types.retriever_status.RetrieverStatus"]
    """<p>The status of the retriever.</p>"""
    display_name: NotRequired["capo_qbusiness.types.retriever_name.RetrieverName"]
    """<p>The name of the retriever.</p>"""
    configuration: NotRequired[
        "capo_qbusiness.types.retriever_configuration.RetrieverConfiguration"
    ]
    role_arn: NotRequired["capo_qbusiness.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the role with the permission to access the retriever and required resources.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the retriever was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the retriever was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRetrieverResponse:
    out: GetRetrieverResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("retrieverId") is not None:
        out["retriever_id"] = data["retrieverId"]
    if data.get("retrieverArn") is not None:
        out["retriever_arn"] = data["retrieverArn"]
    if data.get("type") is not None:
        import capo_qbusiness.types.retriever_type

        out["type"] = capo_qbusiness.types.retriever_type._deserialize_json(
            data["type"]
        )
    if data.get("status") is not None:
        import capo_qbusiness.types.retriever_status

        out["status"] = capo_qbusiness.types.retriever_status._deserialize_json(
            data["status"]
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("configuration") is not None:
        import capo_qbusiness.types.retriever_configuration

        out["configuration"] = (
            capo_qbusiness.types.retriever_configuration._deserialize_json(
                data["configuration"]
            )
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
