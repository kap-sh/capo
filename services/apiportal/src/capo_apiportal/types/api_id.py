"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiId``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.identifier_parts


class ApiId(TypedDict, closed=True):
    identifier_parts: NotRequired[
        "capo_apiportal.types.identifier_parts.IdentifierParts"
    ]
    """The resource, method, and path that identify the API."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiId:
    out: ApiId = {}  # type: ignore[typeddict-item]
    if data.get("identifierParts") is not None:
        import capo_apiportal.types.identifier_parts

        out["identifier_parts"] = (
            capo_apiportal.types.identifier_parts._deserialize_json(
                data["identifierParts"]
            )
        )
    return out
