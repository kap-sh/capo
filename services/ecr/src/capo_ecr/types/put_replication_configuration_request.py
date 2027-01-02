"""Generated from Smithy shape ``com.amazonaws.ecr#PutReplicationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.replication_configuration


class PutReplicationConfigurationRequest(TypedDict, closed=True):
    replication_configuration: (
        "capo_ecr.types.replication_configuration.ReplicationConfiguration"
    )
    """<p>An object representing the replication configuration for a registry.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutReplicationConfigurationRequest) -> dict:
    out: dict = {}
    import capo_ecr.types.replication_configuration

    out["replicationConfiguration"] = (
        capo_ecr.types.replication_configuration._serialize_aws_json_1_1(
            value["replication_configuration"]
        )
    )
    return out
