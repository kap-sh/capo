"""Generated from Smithy shape ``com.amazonaws.secretsmanager#RemoveRegionsFromReplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_secrets_manager.types.remove_replica_region_list_type
    import capo_secrets_manager.types.secret_id_type


class RemoveRegionsFromReplicationRequest(TypedDict, closed=True):
    secret_id: "capo_secrets_manager.types.secret_id_type.SecretIdType"
    """<p>The ARN or name of the secret.</p>"""
    remove_replica_regions: "capo_secrets_manager.types.remove_replica_region_list_type.RemoveReplicaRegionListType"
    """<p>The Regions of the replicas to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveRegionsFromReplicationRequest) -> dict:
    out: dict = {}
    out["SecretId"] = value["secret_id"]
    import capo_secrets_manager.types.remove_replica_region_list_type

    out["RemoveReplicaRegions"] = (
        capo_secrets_manager.types.remove_replica_region_list_type._serialize_aws_json_1_1(
            value["remove_replica_regions"]
        )
    )
    return out
