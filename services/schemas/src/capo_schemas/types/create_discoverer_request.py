"""Generated from Smithy shape ``com.amazonaws.schemas#CreateDiscovererRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__boolean
    import capo_schemas.types.__string_min0_max256
    import capo_schemas.types.__string_min20_max1600
    import capo_schemas.types.tags


class CreateDiscovererRequest(TypedDict, closed=True):
    description: NotRequired[
        "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
    ]
    """<p>A description for the discoverer.</p>"""
    source_arn: NotRequired[
        "capo_schemas.types.__string_min20_max1600.__stringMin20Max1600"
    ]
    """<p>The ARN of the event bus.</p>"""
    cross_account: NotRequired["capo_schemas.types.__boolean.__boolean"]
    """<p>Support discovery of schemas in events sent to the bus from another account. (default: true).</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDiscovererRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    if "source_arn" in value:
        out["SourceArn"] = value["source_arn"]
    if "cross_account" in value:
        out["CrossAccount"] = value["cross_account"]
    if "tags" in value:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._serialize_json(value["tags"])
    return out
