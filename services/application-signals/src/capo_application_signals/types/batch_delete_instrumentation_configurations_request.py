"""Generated from Smithy shape ``com.amazonaws.applicationsignals#BatchDeleteInstrumentationConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.batch_delete_deletion_target


class BatchDeleteInstrumentationConfigurationsRequest(TypedDict, closed=True):
    deletion_target: "capo_application_signals.types.batch_delete_deletion_target.BatchDeleteDeletionTarget"
    """The deletion target - either bulk by scope or targeted by ARN list."""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteInstrumentationConfigurationsRequest) -> dict:
    out: dict = {}
    import capo_application_signals.types.batch_delete_deletion_target

    out["DeletionTarget"] = (
        capo_application_signals.types.batch_delete_deletion_target._serialize_json(
            value["deletion_target"]
        )
    )
    return out
