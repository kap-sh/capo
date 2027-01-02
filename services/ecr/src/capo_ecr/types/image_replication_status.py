"""Generated from Smithy shape ``com.amazonaws.ecr#ImageReplicationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.region
    import capo_ecr.types.registry_id
    import capo_ecr.types.replication_error
    import capo_ecr.types.replication_status


class ImageReplicationStatus(TypedDict, closed=True):
    region: NotRequired["capo_ecr.types.region.Region"]
    """<p>The destination Region for the image replication.</p>"""
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry to which the image belongs.</p>"""
    status: NotRequired["capo_ecr.types.replication_status.ReplicationStatus"]
    """<p>The image replication status.</p>"""
    failure_code: NotRequired["capo_ecr.types.replication_error.ReplicationError"]
    """<p>The failure code for a replication that has failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageReplicationStatus:
    out: ImageReplicationStatus = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("status") is not None:
        import capo_ecr.types.replication_status

        out["status"] = capo_ecr.types.replication_status._deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    return out
