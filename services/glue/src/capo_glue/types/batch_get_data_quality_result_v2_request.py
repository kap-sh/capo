"""Generated from Smithy shape ``com.amazonaws.glue#BatchGetDataQualityResultV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_result_v2_id_list


class BatchGetDataQualityResultV2Request(TypedDict, closed=True):
    result_ids: (
        "capo_glue.types.data_quality_result_v2_id_list.DataQualityResultV2IdList"
    )
    """<p>A list of unique result IDs for the data quality results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetDataQualityResultV2Request) -> dict:
    out: dict = {}
    import capo_glue.types.data_quality_result_v2_id_list

    out["ResultIds"] = (
        capo_glue.types.data_quality_result_v2_id_list._serialize_aws_json_1_1(
            value["result_ids"]
        )
    )
    return out
