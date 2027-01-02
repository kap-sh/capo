"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationJobDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mgn.types.code_generation_output_format_status_details_map
    import capo_mgn.types.large_bounded_string
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id
    import capo_mgn.types.network_migration_job_id
    import capo_mgn.types.network_migration_job_status


class NetworkMigrationCodeGenerationJobDetails(TypedDict, closed=True):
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
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the job was created.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the job completed or failed.</p>"""
    status: NotRequired[
        "capo_mgn.types.network_migration_job_status.NetworkMigrationJobStatus"
    ]
    """<p>The current status of the code generation job.</p>"""
    status_details: NotRequired[
        "capo_mgn.types.large_bounded_string.LargeBoundedString"
    ]
    """<p>Detailed status information about the job.</p>"""
    code_generation_output_format_status_details_map: NotRequired[
        "capo_mgn.types.code_generation_output_format_status_details_map.CodeGenerationOutputFormatStatusDetailsMap"
    ]
    """<p>A map of output format types to their status details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationCodeGenerationJobDetails:
    out: NetworkMigrationCodeGenerationJobDetails = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("networkMigrationExecutionID") is not None:
        out["network_migration_execution_id"] = data["networkMigrationExecutionID"]
    if data.get("networkMigrationDefinitionID") is not None:
        out["network_migration_definition_id"] = data["networkMigrationDefinitionID"]
    if data.get("createdAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["created_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("endedAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["ended_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["endedAt"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusDetails") is not None:
        out["status_details"] = data["statusDetails"]
    if data.get("codeGenerationOutputFormatStatusDetailsMap") is not None:
        import capo_mgn.types.code_generation_output_format_status_details_map

        out["code_generation_output_format_status_details_map"] = (
            capo_mgn.types.code_generation_output_format_status_details_map._deserialize_json(
                data["codeGenerationOutputFormatStatusDetailsMap"]
            )
        )
    return out
