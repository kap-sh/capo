"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateViewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.tag_map
    import capo_cloudwatchomni.types.view_definition
    import capo_cloudwatchomni.types.view_description
    import capo_cloudwatchomni.types.view_name


class CreateViewRequest(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.view_name.ViewName"
    """The name of the view. Must begin with the "view." prefix. View names must be unique within the account and region."""
    definition: "capo_cloudwatchomni.types.view_definition.ViewDefinition"
    """The SQL query that defines the view."""
    description: NotRequired[
        "capo_cloudwatchomni.types.view_description.ViewDescription"
    ]
    """A description of the view."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """Resource tags."""
    client_token: NotRequired["str"]
    """Idempotency token for safe retries. Retrying with the same token returns the original view instead of creating a duplicate."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateViewRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["definition"] = value["definition"]
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
