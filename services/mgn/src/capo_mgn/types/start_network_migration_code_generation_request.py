"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationCodeGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.code_generation_output_format_types
    import capo_mgn.types.network_migration_definition_id
    import capo_mgn.types.network_migration_execution_id


class StartNetworkMigrationCodeGenerationRequest(TypedDict, closed=True):
    network_migration_execution_id: (
        "capo_mgn.types.network_migration_execution_id.NetworkMigrationExecutionID"
    )
    """<p>The unique identifier of the network migration execution.</p>"""
    network_migration_definition_id: (
        "capo_mgn.types.network_migration_definition_id.NetworkMigrationDefinitionID"
    )
    """<p>The unique identifier of the network migration definition.</p>"""
    code_generation_output_format_types: NotRequired[
        "capo_mgn.types.code_generation_output_format_types.CodeGenerationOutputFormatTypes"
    ]
    """<p>The output format types for code generation, such as CloudFormation or Terraform.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartNetworkMigrationCodeGenerationRequest) -> dict:
    out: dict = {}
    out["networkMigrationExecutionID"] = value["network_migration_execution_id"]
    out["networkMigrationDefinitionID"] = value["network_migration_definition_id"]
    if "code_generation_output_format_types" in value:
        import capo_mgn.types.code_generation_output_format_types

        out["codeGenerationOutputFormatTypes"] = (
            capo_mgn.types.code_generation_output_format_types._serialize_json(
                value["code_generation_output_format_types"]
            )
        )
    return out
