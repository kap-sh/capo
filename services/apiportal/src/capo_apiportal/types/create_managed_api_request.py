"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateManagedApiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.api_signature
    import capo_apiportal.types.tags


class CreateManagedApiRequest(TypedDict, closed=True):
    api_signature: "capo_apiportal.types.api_signature.ApiSignature"
    """The resource, method, host, port, and path that identify the API."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: CreateManagedApiRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.api_signature

    out["apiSignature"] = capo_apiportal.types.api_signature.serialize_json(
        value["api_signature"]
    )
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateManagedApiRequest:
    out: CreateManagedApiRequest = {}  # type: ignore[typeddict-item]
    if data.get("apiSignature") is not None:
        import capo_apiportal.types.api_signature

        out["api_signature"] = capo_apiportal.types.api_signature.deserialize_json(
            data["apiSignature"]
        )
    else:
        raise DeserializationError("CreateManagedApiRequest.api_signature required")
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
