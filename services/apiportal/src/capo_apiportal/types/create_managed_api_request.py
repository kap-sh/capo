"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateManagedApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_signature
    import capo_apiportal.types.tags


class CreateManagedApiRequest(TypedDict, closed=True):
    api_signature: "capo_apiportal.types.api_signature.ApiSignature"
    """The resource, method, host, port, and path that identify the API."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateManagedApiRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.api_signature

    out["apiSignature"] = capo_apiportal.types.api_signature._serialize_json(
        value["api_signature"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
