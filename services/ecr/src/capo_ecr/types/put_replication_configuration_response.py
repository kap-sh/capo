"""Generated from Smithy shape ``com.amazonaws.ecr#PutReplicationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.replication_configuration


class PutReplicationConfigurationResponse(TypedDict, closed=True):
    replication_configuration: NotRequired[
        "capo_ecr.types.replication_configuration.ReplicationConfiguration"
    ]
    """<p>The contents of the replication configuration for the registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutReplicationConfigurationResponse:
    out: PutReplicationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("replicationConfiguration") is not None:
        import capo_ecr.types.replication_configuration

        out["replication_configuration"] = (
            capo_ecr.types.replication_configuration._deserialize_aws_json_1_1(
                data["replicationConfiguration"]
            )
        )
    return out
