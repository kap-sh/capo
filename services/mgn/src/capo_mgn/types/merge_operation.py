"""Generated from Smithy shape ``com.amazonaws.mgn#MergeOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.merge_constructs


class MergeOperation(TypedDict, closed=True):
    merge_constructs: NotRequired["capo_mgn.types.merge_constructs.MergeConstructs"]
    """<p>The list of constructs to merge into the target.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MergeOperation) -> dict:
    out: dict = {}
    if "merge_constructs" in value:
        import capo_mgn.types.merge_constructs

        out["mergeConstructs"] = capo_mgn.types.merge_constructs._serialize_json(
            value["merge_constructs"]
        )
    return out
