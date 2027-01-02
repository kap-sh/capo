"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.resource_arn
    import capo_observabilityadmin.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_observabilityadmin.types.resource_arn.ResourceArn"
    """<p> The Amazon Resource Name (ARN) of the telemetry rule resource to remove tags from. </p>"""
    tag_keys: "capo_observabilityadmin.types.tag_key_list.TagKeyList"
    """<p> The list of tag keys to remove from the telemetry rule resource. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_observabilityadmin.types.tag_key_list

    out["TagKeys"] = capo_observabilityadmin.types.tag_key_list._serialize_json(
        value["tag_keys"]
    )
    return out
