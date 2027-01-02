"""Generated from Smithy shape ``com.amazonaws.rum#BatchDeleteRumMetricDefinitionsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.batch_delete_rum_metric_definitions_error

BatchDeleteRumMetricDefinitionsErrors: TypeAlias = list[
    "capo_rum.types.batch_delete_rum_metric_definitions_error.BatchDeleteRumMetricDefinitionsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeleteRumMetricDefinitionsErrors:
    import capo_rum.types.batch_delete_rum_metric_definitions_error

    out: BatchDeleteRumMetricDefinitionsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rum.types.batch_delete_rum_metric_definitions_error._deserialize_json(
                item
            )
        )
    return out
