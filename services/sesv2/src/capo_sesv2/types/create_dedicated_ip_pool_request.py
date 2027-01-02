"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateDedicatedIpPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.pool_name
    import capo_sesv2.types.scaling_mode
    import capo_sesv2.types.tag_list


class CreateDedicatedIpPoolRequest(TypedDict, closed=True):
    pool_name: "capo_sesv2.types.pool_name.PoolName"
    """<p>The name of the dedicated IP pool.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An object that defines the tags (keys and values) that you want to associate with the pool.</p>"""
    scaling_mode: NotRequired["capo_sesv2.types.scaling_mode.ScalingMode"]
    """<p>The type of scaling mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDedicatedIpPoolRequest) -> dict:
    out: dict = {}
    out["PoolName"] = value["pool_name"]
    if "tags" in value:
        import capo_sesv2.types.tag_list

        out["Tags"] = capo_sesv2.types.tag_list._serialize_json(value["tags"])
    if "scaling_mode" in value:
        import capo_sesv2.types.scaling_mode

        out["ScalingMode"] = capo_sesv2.types.scaling_mode._serialize_json(
            value["scaling_mode"]
        )
    return out
