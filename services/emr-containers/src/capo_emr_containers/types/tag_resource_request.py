"""Generated from Smithy shape ``com.amazonaws.emrcontainers#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.rsi_arn
    import capo_emr_containers.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_emr_containers.types.rsi_arn.RsiArn"
    """<p>The ARN of resources.</p>"""
    tags: "capo_emr_containers.types.tag_map.TagMap"
    """<p>The tags assigned to resources.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_emr_containers.types.tag_map

    out["tags"] = capo_emr_containers.types.tag_map._serialize_json(value["tags"])
    return out
