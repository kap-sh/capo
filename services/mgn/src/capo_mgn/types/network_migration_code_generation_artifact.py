"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationArtifact``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mgn.types.checksum
    import capo_mgn.types.logical_id
    import capo_mgn.types.network_migration_code_generation_artifact_id
    import capo_mgn.types.network_migration_code_generation_artifact_sub_type
    import capo_mgn.types.network_migration_code_generation_artifact_type
    import capo_mgn.types.s3_configuration


class NetworkMigrationCodeGenerationArtifact(TypedDict, closed=True):
    artifact_id: NotRequired[
        "capo_mgn.types.network_migration_code_generation_artifact_id.NetworkMigrationCodeGenerationArtifactID"
    ]
    """<p>The unique identifier of the artifact.</p>"""
    artifact_type: NotRequired[
        "capo_mgn.types.network_migration_code_generation_artifact_type.NetworkMigrationCodeGenerationArtifactType"
    ]
    """<p>The type of the generated artifact.</p>"""
    artifact_sub_type: NotRequired[
        "capo_mgn.types.network_migration_code_generation_artifact_sub_type.NetworkMigrationCodeGenerationArtifactSubType"
    ]
    """<p>The sub-type of the artifact for further classification.</p>"""
    logical_id: NotRequired["capo_mgn.types.logical_id.LogicalID"]
    """<p>The logical identifier for the artifact.</p>"""
    output_s3_configuration: NotRequired[
        "capo_mgn.types.s3_configuration.S3Configuration"
    ]
    """<p>The S3 location where the artifact is stored.</p>"""
    checksum: NotRequired["capo_mgn.types.checksum.Checksum"]
    """<p>The checksum of the artifact for integrity verification.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the artifact was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationCodeGenerationArtifact:
    out: NetworkMigrationCodeGenerationArtifact = {}  # type: ignore[typeddict-item]
    if data.get("artifactID") is not None:
        out["artifact_id"] = data["artifactID"]
    if data.get("artifactType") is not None:
        out["artifact_type"] = data["artifactType"]
    if data.get("artifactSubType") is not None:
        out["artifact_sub_type"] = data["artifactSubType"]
    if data.get("logicalID") is not None:
        out["logical_id"] = data["logicalID"]
    if data.get("outputS3Configuration") is not None:
        import capo_mgn.types.s3_configuration

        out["output_s3_configuration"] = (
            capo_mgn.types.s3_configuration._deserialize_json(
                data["outputS3Configuration"]
            )
        )
    if data.get("checksum") is not None:
        import capo_mgn.types.checksum

        out["checksum"] = capo_mgn.types.checksum._deserialize_json(data["checksum"])
    if data.get("createdAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["created_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    return out
