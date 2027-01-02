"""Generated from Smithy shape ``com.amazonaws.ssmincidents#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the response plan you're adding the tags to.</p>"""
    tags: "capo_ssm_incidents.types.tag_map.TagMap"
    """<p>A list of tags to add to the response plan.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_ssm_incidents.types.tag_map

    out["tags"] = capo_ssm_incidents.types.tag_map._serialize_json(value["tags"])
    return out
