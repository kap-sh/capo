"""Generated from Smithy shape ``com.amazonaws.kendra#DescribeFaqRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.faq_id
    import capo_kendra.types.index_id


class DescribeFaqRequest(TypedDict, closed=True):
    id: "capo_kendra.types.faq_id.FaqId"
    """<p>The identifier of the FAQ you want to get information on.</p>"""
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index for the FAQ.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeFaqRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["IndexId"] = value["index_id"]
    return out
