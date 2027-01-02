"""Generated from Smithy shape ``com.amazonaws.rum#BatchCreateRumMetricDefinitionsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.batch_create_rum_metric_definitions_error

BatchCreateRumMetricDefinitionsErrors: TypeAlias = list[
    "capo_rum.types.batch_create_rum_metric_definitions_error.BatchCreateRumMetricDefinitionsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchCreateRumMetricDefinitionsErrors:
    import capo_rum.types.batch_create_rum_metric_definitions_error

    out: BatchCreateRumMetricDefinitionsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rum.types.batch_create_rum_metric_definitions_error._deserialize_json(
                item
            )
        )
    return out
