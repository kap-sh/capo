"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetTableOptimizerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.batch_get_table_optimizer_errors
    import capo_glue.types.batch_table_optimizers


class BatchGetTableOptimizerResponse(TypedDict, closed=True):
    table_optimizers: NotRequired[
        "capo_glue.types.batch_table_optimizers.BatchTableOptimizers"
    ]
    """<p>A list of <code>BatchTableOptimizer</code> objects.</p>"""
    failures: NotRequired[
        "capo_glue.types.batch_get_table_optimizer_errors.BatchGetTableOptimizerErrors"
    ]
    """<p>A list of errors from the operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetTableOptimizerResponse:
    out: BatchGetTableOptimizerResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableOptimizers") is not None:
        import capo_glue.types.batch_table_optimizers

        out["table_optimizers"] = (
            capo_glue.types.batch_table_optimizers._deserialize_aws_json_1_1(
                data["TableOptimizers"]
            )
        )
    if data.get("Failures") is not None:
        import capo_glue.types.batch_get_table_optimizer_errors

        out["failures"] = (
            capo_glue.types.batch_get_table_optimizer_errors._deserialize_aws_json_1_1(
                data["Failures"]
            )
        )
    return out
