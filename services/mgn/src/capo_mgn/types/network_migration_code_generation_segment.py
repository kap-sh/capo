"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mgn.types.logical_id
    import capo_mgn.types.network_migration_code_generation_artifacts
    import capo_mgn.types.network_migration_code_generation_segment_type
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id
    import capo_mgn.types.network_migration_job_id
    import capo_mgn.types.referenced_segments_list
    import capo_mgn.types.segment_id


class NetworkMigrationCodeGenerationSegment(TypedDict, closed=True):
    job_id: NotRequired["capo_mgn.types.network_migration_job_id.NetworkMigrationJobID"]
    """<p>The unique identifier of the code generation job.</p>"""
    network_migration_execution_id: NotRequired[
        "capo_mgn.types.network_migration_execution_id.NetworkMigrationExecutionID"
    ]
    """<p>The unique identifier of the network migration execution.</p>"""
    network_migration_definition_id: NotRequired[
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    ]
    """<p>The unique identifier of the network migration definition.</p>"""
    segment_id: NotRequired["capo_mgn.types.segment_id.SegmentID"]
    """<p>The unique identifier of the segment.</p>"""
    segment_type: NotRequired[
        "capo_mgn.types.network_migration_code_generation_segment_type.NetworkMigrationCodeGenerationSegmentType"
    ]
    """<p>The type of the segment.</p>"""
    logical_id: NotRequired["capo_mgn.types.logical_id.LogicalID"]
    """<p>The logical identifier for the segment.</p>"""
    mapper_segment_id: NotRequired["capo_mgn.types.segment_id.SegmentID"]
    """<p>The ID of the mapper segment that this code generation segment was created from.</p>"""
    artifacts: NotRequired[
        "capo_mgn.types.network_migration_code_generation_artifacts.NetworkMigrationCodeGenerationArtifacts"
    ]
    """<p>A list of artifacts generated for this segment.</p>"""
    referenced_segments: NotRequired[
        "capo_mgn.types.referenced_segments_list.referencedSegmentsList"
    ]
    """<p>A list of other segments that this segment depends on or references.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the segment was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationCodeGenerationSegment:
    out: NetworkMigrationCodeGenerationSegment = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("networkMigrationExecutionID") is not None:
        out["network_migration_execution_id"] = data["networkMigrationExecutionID"]
    if data.get("networkMigrationDefinitionID") is not None:
        out["network_migration_definition_id"] = data["networkMigrationDefinitionID"]
    if data.get("segmentID") is not None:
        out["segment_id"] = data["segmentID"]
    if data.get("segmentType") is not None:
        out["segment_type"] = data["segmentType"]
    if data.get("logicalID") is not None:
        out["logical_id"] = data["logicalID"]
    if data.get("mapperSegmentID") is not None:
        out["mapper_segment_id"] = data["mapperSegmentID"]
    if data.get("artifacts") is not None:
        import capo_mgn.types.network_migration_code_generation_artifacts

        out["artifacts"] = (
            capo_mgn.types.network_migration_code_generation_artifacts._deserialize_json(
                data["artifacts"]
            )
        )
    if data.get("referencedSegments") is not None:
        import capo_mgn.types.referenced_segments_list

        out["referenced_segments"] = (
            capo_mgn.types.referenced_segments_list._deserialize_json(
                data["referencedSegments"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["created_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    return out
