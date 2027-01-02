"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BatchDeleteDeletionTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_application_signals.errors import SerializationError
from capo_application_signals.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_application_signals.types.batch_delete_by_resource_arns
    import capo_application_signals.types.batch_delete_scope


class BatchDeleteDeletionTargetScopeMember(TypedDict, closed=True):
    Scope: "capo_application_signals.types.batch_delete_scope.BatchDeleteScope"


class BatchDeleteDeletionTargetResourceArnsMember(TypedDict, closed=True):
    ResourceArns: "capo_application_signals.types.batch_delete_by_resource_arns.BatchDeleteByResourceArns"


BatchDeleteDeletionTarget: TypeAlias = (
    BatchDeleteDeletionTargetScopeMember
    | BatchDeleteDeletionTargetResourceArnsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteDeletionTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"BatchDeleteDeletionTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Scope" in value:
        import capo_application_signals.types.batch_delete_scope

        return {
            "Scope": capo_application_signals.types.batch_delete_scope._serialize_json(
                value["Scope"]
            )
        }
    elif "ResourceArns" in value:
        import capo_application_signals.types.batch_delete_by_resource_arns

        return {
            "ResourceArns": capo_application_signals.types.batch_delete_by_resource_arns._serialize_json(
                value["ResourceArns"]
            )
        }
    else:
        raise SerializationError("BatchDeleteDeletionTarget: no variant present")
