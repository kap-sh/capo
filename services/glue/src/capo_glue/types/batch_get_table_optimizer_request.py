"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetTableOptimizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.batch_get_table_optimizer_entries


class BatchGetTableOptimizerRequest(TypedDict, closed=True):
    entries: "capo_glue.types.batch_get_table_optimizer_entries.BatchGetTableOptimizerEntries"
    """<p>A list of <code>BatchGetTableOptimizerEntry</code> objects specifying the table optimizers to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetTableOptimizerRequest) -> dict:
    out: dict = {}
    import capo_glue.types.batch_get_table_optimizer_entries

    out["Entries"] = (
        capo_glue.types.batch_get_table_optimizer_entries._serialize_aws_json_1_1(
            value["entries"]
        )
    )
    return out
