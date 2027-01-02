"""Generated from Smithy shape ``com.amazonaws.launchwizard#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.tags


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_launch_wizard.types.tags.Tags"
    """<p>One or more tags to attach to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_launch_wizard.types.tags

    out["tags"] = capo_launch_wizard.types.tags._serialize_json(value["tags"])
    return out
