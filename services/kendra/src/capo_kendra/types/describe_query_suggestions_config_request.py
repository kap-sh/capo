"""Generated from Smithy shape ``com.amazonaws.kendra#DescribeQuerySuggestionsConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.index_id


class DescribeQuerySuggestionsConfigRequest(TypedDict, closed=True):
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index with query suggestions that you want to get information on.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeQuerySuggestionsConfigRequest) -> dict:
    out: dict = {}
    out["IndexId"] = value["index_id"]
    return out
