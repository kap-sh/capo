"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ExtensionDefaults``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.clearable_role_arn
    import capo_cloudextensions.types.interface_defaults


class ExtensionDefaults(TypedDict, closed=True):
    execution_role: NotRequired[
        "capo_cloudextensions.types.clearable_role_arn.ClearableRoleArn"
    ]
    """The IAM role an extension should assume when calling AWS services. This role must be assumable by the Cloud Extensions Runtime's principal. On update, an empty string removes the default role."""
    interface_defaults: NotRequired[
        "capo_cloudextensions.types.interface_defaults.InterfaceDefaults"
    ]
    """Default options for the interfaces of the extensions in this profile, by interface type."""


# --- restJson1 ser/de ---
def _serialize_json(value: ExtensionDefaults) -> dict:
    out: dict = {}
    if "execution_role" in value:
        out["executionRole"] = value["execution_role"]
    if "interface_defaults" in value:
        import capo_cloudextensions.types.interface_defaults

        out["interfaceDefaults"] = (
            capo_cloudextensions.types.interface_defaults._serialize_json(
                value["interface_defaults"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ExtensionDefaults:
    out: ExtensionDefaults = {}  # type: ignore[typeddict-item]
    if data.get("executionRole") is not None:
        out["execution_role"] = data["executionRole"]
    if data.get("interfaceDefaults") is not None:
        import capo_cloudextensions.types.interface_defaults

        out["interface_defaults"] = (
            capo_cloudextensions.types.interface_defaults._deserialize_json(
                data["interfaceDefaults"]
            )
        )
    return out


def _redact_sensitive(value: ExtensionDefaults) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "interface_defaults" in value:
        import capo_cloudextensions.types.interface_defaults

        out["interface_defaults"] = (
            capo_cloudextensions.types.interface_defaults._redact_sensitive(
                value["interface_defaults"]
            )
        )
    return out
