"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationMappingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id
    import capo_mgn.types.security_group_mapping_strategy


class StartNetworkMigrationMappingRequest(TypedDict, closed=True):
    network_migration_execution_id: (
        "capo_mgn.types.network_migration_execution_id.NetworkMigrationExecutionID"
    )
    """<p>The unique identifier of the network migration execution.</p>"""
    network_migration_definition_id: (
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    )
    """<p>The unique identifier of the network migration definition.</p>"""
    security_group_mapping_strategy: NotRequired[
        "capo_mgn.types.security_group_mapping_strategy.SecurityGroupMappingStrategy"
    ]
    """<p>The security group mapping strategy to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartNetworkMigrationMappingRequest) -> dict:
    out: dict = {}
    out["networkMigrationExecutionID"] = value["network_migration_execution_id"]
    out["networkMigrationDefinitionID"] = value["network_migration_definition_id"]
    if "security_group_mapping_strategy" in value:
        out["securityGroupMappingStrategy"] = value["security_group_mapping_strategy"]
    return out
