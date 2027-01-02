"""Generated from Smithy shape ``com.amazonaws.cloudextensions#InterfaceDefaults``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.http_interface_defaults


class InterfaceDefaults(TypedDict, closed=True):
    http: NotRequired[
        "capo_cloudextensions.types.http_interface_defaults.HttpInterfaceDefaults"
    ]
    """Default options for HTTP interfaces."""


# --- restJson1 ser/de ---
def _serialize_json(value: InterfaceDefaults) -> dict:
    out: dict = {}
    if "http" in value:
        import capo_cloudextensions.types.http_interface_defaults

        out["http"] = (
            capo_cloudextensions.types.http_interface_defaults._serialize_json(
                value["http"]
            )
        )
    return out


def _deserialize_json(data: dict) -> InterfaceDefaults:
    out: InterfaceDefaults = {}  # type: ignore[typeddict-item]
    if data.get("http") is not None:
        import capo_cloudextensions.types.http_interface_defaults

        out["http"] = (
            capo_cloudextensions.types.http_interface_defaults._deserialize_json(
                data["http"]
            )
        )
    return out


def _redact_sensitive(value: InterfaceDefaults) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "http" in value:
        import capo_cloudextensions.types.http_interface_defaults

        out["http"] = (
            capo_cloudextensions.types.http_interface_defaults._redact_sensitive(
                value["http"]
            )
        )
    return out
