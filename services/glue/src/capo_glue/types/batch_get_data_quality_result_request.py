"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetDataQualityResultRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_result_ids


class BatchGetDataQualityResultRequest(TypedDict, closed=True):
    result_ids: "capo_glue.types.data_quality_result_ids.DataQualityResultIds"
    """<p>A list of unique result IDs for the data quality results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetDataQualityResultRequest) -> dict:
    out: dict = {}
    import capo_glue.types.data_quality_result_ids

    out["ResultIds"] = capo_glue.types.data_quality_result_ids._serialize_aws_json_1_1(
        value["result_ids"]
    )
    return out
