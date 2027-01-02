"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_migrationhuborchestrator.errors import (
    SerializationError,
)
from capo_migrationhuborchestrator.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.migration_workflow_id


class TemplateSourceWorkflowIdMember(TypedDict, closed=True):
    workflowId: (
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    )


TemplateSource: TypeAlias = TemplateSourceWorkflowIdMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TemplateSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "workflowId" in value:
        return {"workflowId": value["workflowId"]}
    else:
        raise SerializationError("TemplateSource: no variant present")
