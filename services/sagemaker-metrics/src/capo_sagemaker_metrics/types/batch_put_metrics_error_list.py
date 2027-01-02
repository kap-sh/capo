"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#BatchPutMetricsErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_metrics.types.batch_put_metrics_error

BatchPutMetricsErrorList: TypeAlias = list[
    "capo_sagemaker_metrics.types.batch_put_metrics_error.BatchPutMetricsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutMetricsErrorList:
    import capo_sagemaker_metrics.types.batch_put_metrics_error

    out: BatchPutMetricsErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_metrics.types.batch_put_metrics_error._deserialize_json(item)
        )
    return out
