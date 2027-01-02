"""Generated from Smithy shape ``com.amazonaws.omics#CreateRunGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_group_arn
    import capo_omics.types.run_group_id
    import capo_omics.types.tag_map


class CreateRunGroupResponse(TypedDict, closed=True):
    arn: NotRequired["capo_omics.types.run_group_arn.RunGroupArn"]
    """<p>The group's ARN.</p>"""
    id: NotRequired["capo_omics.types.run_group_id.RunGroupId"]
    """<p>The group's ID.</p>"""
    tags: NotRequired["capo_omics.types.tag_map.TagMap"]
    """<p>Tags for the run group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRunGroupResponse:
    out: CreateRunGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("tags") is not None:
        import capo_omics.types.tag_map

        out["tags"] = capo_omics.types.tag_map._deserialize_json(data["tags"])
    return out
