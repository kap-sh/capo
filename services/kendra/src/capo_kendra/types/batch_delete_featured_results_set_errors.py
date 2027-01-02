"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteFeaturedResultsSetErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.batch_delete_featured_results_set_error

BatchDeleteFeaturedResultsSetErrors: TypeAlias = list[
    "capo_kendra.types.batch_delete_featured_results_set_error.BatchDeleteFeaturedResultsSetError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteFeaturedResultsSetErrors:
    import capo_kendra.types.batch_delete_featured_results_set_error

    out: BatchDeleteFeaturedResultsSetErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.batch_delete_featured_results_set_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
