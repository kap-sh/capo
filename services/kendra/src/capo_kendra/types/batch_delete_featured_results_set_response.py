"""Generated from Smithy shape ``com.amazonaws.kendra#BatchDeleteFeaturedResultsSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.batch_delete_featured_results_set_errors


class BatchDeleteFeaturedResultsSetResponse(TypedDict, closed=True):
    errors: "capo_kendra.types.batch_delete_featured_results_set_errors.BatchDeleteFeaturedResultsSetErrors"
    """<p>The list of errors for the featured results set IDs, explaining why they couldn't be removed from the index.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteFeaturedResultsSetResponse:
    out: BatchDeleteFeaturedResultsSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_kendra.types.batch_delete_featured_results_set_errors

        out["errors"] = (
            capo_kendra.types.batch_delete_featured_results_set_errors._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
