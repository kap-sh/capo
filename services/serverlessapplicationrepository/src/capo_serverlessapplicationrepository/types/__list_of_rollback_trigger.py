"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfRollbackTrigger``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.rollback_trigger

__listOfRollbackTrigger: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.rollback_trigger.RollbackTrigger"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfRollbackTrigger) -> list:
    import capo_serverlessapplicationrepository.types.rollback_trigger

    out: list = []
    for item in value:
        out.append(
            capo_serverlessapplicationrepository.types.rollback_trigger._serialize_json(
                item
            )
        )
    return out
