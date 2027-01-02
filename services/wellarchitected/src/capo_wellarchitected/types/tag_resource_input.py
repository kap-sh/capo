"""Generated from Smithy shape ``com.amazonaws.wellarchitected#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.tag_map
    import capo_wellarchitected.types.workload_arn


class TagResourceInput(TypedDict, closed=True):
    workload_arn: "capo_wellarchitected.types.workload_arn.WorkloadArn"
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>The tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_wellarchitected.types.tag_map

        out["Tags"] = capo_wellarchitected.types.tag_map._serialize_json(value["tags"])
    return out
