"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationMappingUpdateRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id
    import capo_mgn.types.start_network_migration_mapping_update_constructs
    import capo_mgn.types.start_network_migration_mapping_update_segments


class StartNetworkMigrationMappingUpdateRequest(TypedDict, closed=True):
    network_migration_execution_id: (
        "capo_mgn.types.network_migration_execution_id.NetworkMigrationExecutionID"
    )
    """<p>The unique identifier of the network migration execution.</p>"""
    network_migration_definition_id: (
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    )
    """<p>The unique identifier of the network migration definition.</p>"""
    constructs: NotRequired[
        "capo_mgn.types.start_network_migration_mapping_update_constructs.StartNetworkMigrationMappingUpdateConstructs"
    ]
    """<p>A list of construct updates to apply.</p>"""
    segments: NotRequired[
        "capo_mgn.types.start_network_migration_mapping_update_segments.StartNetworkMigrationMappingUpdateSegments"
    ]
    """<p>A list of segment updates to apply.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartNetworkMigrationMappingUpdateRequest) -> dict:
    out: dict = {}
    out["networkMigrationExecutionID"] = value["network_migration_execution_id"]
    out["networkMigrationDefinitionID"] = value["network_migration_definition_id"]
    if "constructs" in value:
        import capo_mgn.types.start_network_migration_mapping_update_constructs

        out["constructs"] = (
            capo_mgn.types.start_network_migration_mapping_update_constructs._serialize_json(
                value["constructs"]
            )
        )
    if "segments" in value:
        import capo_mgn.types.start_network_migration_mapping_update_segments

        out["segments"] = (
            capo_mgn.types.start_network_migration_mapping_update_segments._serialize_json(
                value["segments"]
            )
        )
    return out


def _redact_sensitive(
    value: StartNetworkMigrationMappingUpdateRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "segments" in value:
        import capo_mgn.types.start_network_migration_mapping_update_segments

        out["segments"] = (
            capo_mgn.types.start_network_migration_mapping_update_segments._redact_sensitive(
                value["segments"]
            )
        )
    return out
