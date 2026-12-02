"""Generated from Smithy shape ``com.amazonaws.cloudextensions#Setting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.configuration_id
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.display_name
    import capo_cloudextensions.types.setting_definition
    import capo_cloudextensions.types.string_1_256


class Setting(TypedDict, closed=True):
    id: "capo_cloudextensions.types.configuration_id.ConfigurationId"
    """A unique identifier for this setting within the extension's configuration."""
    display_name: "capo_cloudextensions.types.display_name.DisplayName"
    """A short, human-readable label for this setting, suitable for display in a UI."""
    description: "capo_cloudextensions.types.description_256.Description_256"
    """A description of what this setting controls and how it affects the extension's behavior."""
    required: NotRequired["bool"]
    """Whether the deployer must provide a value for this setting. Defaults to false."""
    active_when: NotRequired["capo_cloudextensions.types.string_1_256.String_1_256"]
    """A conditional expression referencing another setting's id. When specified, this setting is only active (visible and applicable) when the referenced condition is met."""
    definition: "capo_cloudextensions.types.setting_definition.SettingDefinition"
    """The type and constraints for this setting's value."""


# --- restJson1 ser/de ---
def serialize_json(value: Setting) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["displayName"] = value["display_name"]
    out["description"] = value["description"]
    if "required" in value:
        out["required"] = value["required"]
    if "active_when" in value:
        out["activeWhen"] = value["active_when"]
    import capo_cloudextensions.types.setting_definition

    out["definition"] = capo_cloudextensions.types.setting_definition.serialize_json(
        value["definition"]
    )
    return out


def deserialize_json(data: dict) -> Setting:
    out: Setting = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("required") is not None:
        out["required"] = data["required"]
    if data.get("activeWhen") is not None:
        out["active_when"] = data["activeWhen"]
    if data.get("definition") is not None:
        import capo_cloudextensions.types.setting_definition

        out["definition"] = (
            capo_cloudextensions.types.setting_definition.deserialize_json(
                data["definition"]
            )
        )
    else:
        out["definition"] = {"$unknown": {"name": ""}}
    return out
