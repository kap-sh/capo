"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateIngestionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.ingestion_id
    import capo_quicksight.types.ingestion_type
    import capo_quicksight.types.string


class CreateIngestionRequest(TypedDict, closed=True):
    data_set_id: "capo_quicksight.types.string.String"
    """<p>The ID of the dataset used in the ingestion.</p>"""
    ingestion_id: "capo_quicksight.types.ingestion_id.IngestionId"
    """<p>An ID for the ingestion.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    ingestion_type: NotRequired["capo_quicksight.types.ingestion_type.IngestionType"]
    """<p>The type of ingestion that you want to create.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateIngestionRequest) -> dict:
    out: dict = {}
    if "ingestion_type" in value:
        import capo_quicksight.types.ingestion_type

        out["IngestionType"] = capo_quicksight.types.ingestion_type._serialize_json(
            value["ingestion_type"]
        )
    return out
