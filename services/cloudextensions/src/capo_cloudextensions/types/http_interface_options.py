"""Generated from Smithy shape ``com.amazonaws.cloudextensions#HttpInterfaceOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.authentication
    import capo_cloudextensions.types.base_path


class HttpInterfaceOptions(TypedDict, closed=True):
    authentication: NotRequired[
        "capo_cloudextensions.types.authentication.Authentication"
    ]
    """How clients authenticate when calling this interface. Overrides the authentication in the profile's interfaceDefaults."""
    base_path: NotRequired["capo_cloudextensions.types.base_path.BasePath"]
    """The path prefix under which this interface is served. Set by the service; a request that sets it is rejected."""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpInterfaceOptions) -> dict:
    out: dict = {}
    if "authentication" in value:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._serialize_json(
                value["authentication"]
            )
        )
    if "base_path" in value:
        out["basePath"] = value["base_path"]
    return out


def _deserialize_json(data: dict) -> HttpInterfaceOptions:
    out: HttpInterfaceOptions = {}  # type: ignore[typeddict-item]
    if data.get("authentication") is not None:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._deserialize_json(
                data["authentication"]
            )
        )
    if data.get("basePath") is not None:
        out["base_path"] = data["basePath"]
    return out


def _redact_sensitive(value: HttpInterfaceOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication" in value:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._redact_sensitive(
                value["authentication"]
            )
        )
    return out
