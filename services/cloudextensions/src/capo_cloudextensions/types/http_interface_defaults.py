"""Generated from Smithy shape ``com.amazonaws.cloudextensions#HttpInterfaceDefaults``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.authentication


class HttpInterfaceDefaults(TypedDict, closed=True):
    authentication: NotRequired[
        "capo_cloudextensions.types.authentication.Authentication"
    ]
    """The default authentication for clients calling an HTTP interface. Applies unless the profile entry sets authentication in that interface's options."""


# --- restJson1 ser/de ---
def _serialize_json(value: HttpInterfaceDefaults) -> dict:
    out: dict = {}
    if "authentication" in value:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._serialize_json(
                value["authentication"]
            )
        )
    return out


def _deserialize_json(data: dict) -> HttpInterfaceDefaults:
    out: HttpInterfaceDefaults = {}  # type: ignore[typeddict-item]
    if data.get("authentication") is not None:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._deserialize_json(
                data["authentication"]
            )
        )
    return out


def _redact_sensitive(value: HttpInterfaceDefaults) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authentication" in value:
        import capo_cloudextensions.types.authentication

        out["authentication"] = (
            capo_cloudextensions.types.authentication._redact_sensitive(
                value["authentication"]
            )
        )
    return out
