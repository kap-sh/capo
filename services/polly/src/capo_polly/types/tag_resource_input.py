"""Generated from Smithy shape ``com.amazonaws.polly#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_polly.types.amazon_resource_name
    import capo_polly.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_polly.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource to add tags to. You can tag Amazon Polly lexicons and custom voices.</p>"""
    tags: "capo_polly.types.tag_map.TagMap"
    """<p>The tags to add to the resource, as key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_polly.types.tag_map

    out["Tags"] = capo_polly.types.tag_map._serialize_json(value["tags"])
    return out
