"""Generated from Smithy shape ``com.amazonaws.appmesh#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.arn
    import capo_app_mesh.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_app_mesh.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource to delete tags from.</p>"""
    tag_keys: "capo_app_mesh.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to be removed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    import capo_app_mesh.types.tag_key_list

    out["tagKeys"] = capo_app_mesh.types.tag_key_list._serialize_json(value["tag_keys"])
    return out
