"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#GetNamespaceDeletionStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.namespace_deletion_status
    import capo_iotthingsgraph.types.namespace_deletion_status_error_codes
    import capo_iotthingsgraph.types.namespace_name
    import capo_iotthingsgraph.types.string


class GetNamespaceDeletionStatusResponse(TypedDict, closed=True):
    namespace_arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the namespace that is being deleted.</p>"""
    namespace_name: NotRequired[
        "capo_iotthingsgraph.types.namespace_name.NamespaceName"
    ]
    """<p>The name of the namespace that is being deleted.</p>"""
    status: NotRequired[
        "capo_iotthingsgraph.types.namespace_deletion_status.NamespaceDeletionStatus"
    ]
    """<p>The status of the deletion request.</p>"""
    error_code: NotRequired[
        "capo_iotthingsgraph.types.namespace_deletion_status_error_codes.NamespaceDeletionStatusErrorCodes"
    ]
    """<p>An error code returned by the namespace deletion task.</p>"""
    error_message: NotRequired["capo_iotthingsgraph.types.string.String"]
    """<p>An error code returned by the namespace deletion task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetNamespaceDeletionStatusResponse:
    out: GetNamespaceDeletionStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("namespaceArn") is not None:
        out["namespace_arn"] = data["namespaceArn"]
    if data.get("namespaceName") is not None:
        out["namespace_name"] = data["namespaceName"]
    if data.get("status") is not None:
        import capo_iotthingsgraph.types.namespace_deletion_status

        out["status"] = (
            capo_iotthingsgraph.types.namespace_deletion_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("errorCode") is not None:
        import capo_iotthingsgraph.types.namespace_deletion_status_error_codes

        out["error_code"] = (
            capo_iotthingsgraph.types.namespace_deletion_status_error_codes._deserialize_aws_json_1_1(
                data["errorCode"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
