"""Generated from Smithy shape ``com.amazonaws.ecr#UploadLayerPartResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.part_size
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name
    import capo_ecr.types.upload_id


class UploadLayerPartResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The repository name associated with the request.</p>"""
    upload_id: NotRequired["capo_ecr.types.upload_id.UploadId"]
    """<p>The upload ID associated with the request.</p>"""
    last_byte_received: NotRequired["capo_ecr.types.part_size.PartSize"]
    """<p>The integer value of the last byte received in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UploadLayerPartResponse:
    out: UploadLayerPartResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("uploadId") is not None:
        out["upload_id"] = data["uploadId"]
    if data.get("lastByteReceived") is not None:
        out["last_byte_received"] = data["lastByteReceived"]
    return out
