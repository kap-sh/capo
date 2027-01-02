"""Generated from Smithy shape ``com.amazonaws.ecr#StartImageScanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_identifier
    import capo_ecr.types.image_scan_status
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name


class StartImageScanResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The repository name associated with the request.</p>"""
    image_id: NotRequired["capo_ecr.types.image_identifier.ImageIdentifier"]
    image_scan_status: NotRequired["capo_ecr.types.image_scan_status.ImageScanStatus"]
    """<p>The current state of the scan.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartImageScanResponse:
    out: StartImageScanResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("imageId") is not None:
        import capo_ecr.types.image_identifier

        out["image_id"] = capo_ecr.types.image_identifier._deserialize_aws_json_1_1(
            data["imageId"]
        )
    if data.get("imageScanStatus") is not None:
        import capo_ecr.types.image_scan_status

        out["image_scan_status"] = (
            capo_ecr.types.image_scan_status._deserialize_aws_json_1_1(
                data["imageScanStatus"]
            )
        )
    return out
