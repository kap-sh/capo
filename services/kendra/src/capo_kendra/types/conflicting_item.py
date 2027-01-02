"""Generated from Smithy shape ``com.amazonaws.kendra#ConflictingItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.query_text
    import capo_kendra.types.string


class ConflictingItem(TypedDict, closed=True):
    query_text: NotRequired["capo_kendra.types.query_text.QueryText"]
    """<p>The text of the conflicting query.</p>"""
    set_name: NotRequired["capo_kendra.types.string.String"]
    """<p>The name for the set of featured results that the conflicting query belongs to.</p>"""
    set_id: NotRequired["capo_kendra.types.string.String"]
    """<p>The identifier of the set of featured results that the conflicting query belongs to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConflictingItem:
    out: ConflictingItem = {}  # type: ignore[typeddict-item]
    if data.get("QueryText") is not None:
        out["query_text"] = data["QueryText"]
    if data.get("SetName") is not None:
        out["set_name"] = data["SetName"]
    if data.get("SetId") is not None:
        out["set_id"] = data["SetId"]
    return out
