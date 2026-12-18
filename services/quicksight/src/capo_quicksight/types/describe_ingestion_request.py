"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeIngestionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.ingestion_id
    import capo_quicksight.types.string


class DescribeIngestionRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    data_set_id: "capo_quicksight.types.string.String"
    """<p>The ID of the dataset used in the ingestion.</p>"""
    ingestion_id: "capo_quicksight.types.ingestion_id.IngestionId"
    """<p>An ID for the ingestion.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeIngestionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeIngestionRequest:
    out: DescribeIngestionRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    else:
        out["data_set_id"] = ""
    if data.get("IngestionId") is not None:
        out["ingestion_id"] = data["IngestionId"]
    else:
        out["ingestion_id"] = ""
    return out
