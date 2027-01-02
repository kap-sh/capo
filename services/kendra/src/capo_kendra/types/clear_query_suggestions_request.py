"""Generated from Smithy shape ``com.amazonaws.kendra#ClearQuerySuggestionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.index_id


class ClearQuerySuggestionsRequest(TypedDict, closed=True):
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index you want to clear query suggestions from.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClearQuerySuggestionsRequest) -> dict:
    out: dict = {}
    out["IndexId"] = value["index_id"]
    return out
