"""Generated from Smithy shape ``com.amazonaws.medialive#CreateSdiSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.sdi_source_mode
    import capo_medialive.types.sdi_source_type
    import capo_medialive.types.tags


class CreateSdiSourceRequest(TypedDict, closed=True):
    mode: NotRequired["capo_medialive.types.sdi_source_mode.SdiSourceMode"]
    """Applies only if the type is QUAD. Specify the mode for handling the quad-link signal: QUADRANT or INTERLEAVE."""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """Specify a name that is unique in the AWS account. We recommend you assign a name that describes the source, for example curling-cameraA. Names are case-sensitive."""
    request_id: NotRequired["capo_medialive.types.__string.__string"]
    """An ID that you assign to a create request. This ID ensures idempotency when creating resources."""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs."""
    type: NotRequired["capo_medialive.types.sdi_source_type.SdiSourceType"]
    """Specify the type of the SDI source: SINGLE: The source is a single-link source. QUAD: The source is one part of a quad-link source."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSdiSourceRequest) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_medialive.types.sdi_source_mode

        out["mode"] = capo_medialive.types.sdi_source_mode._serialize_json(
            value["mode"]
        )
    if "name" in value:
        out["name"] = value["name"]
    if "request_id" in value:
        out["requestId"] = value["request_id"]
    if "tags" in value:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._serialize_json(value["tags"])
    if "type" in value:
        import capo_medialive.types.sdi_source_type

        out["type"] = capo_medialive.types.sdi_source_type._serialize_json(
            value["type"]
        )
    return out
