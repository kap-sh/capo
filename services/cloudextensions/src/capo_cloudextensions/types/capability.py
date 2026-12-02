"""Generated from Smithy shape ``com.amazonaws.cloudextensions#Capability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_definition
    import capo_cloudextensions.types.configuration_id
    import capo_cloudextensions.types.description_256


class Capability(TypedDict, closed=True):
    id: "capo_cloudextensions.types.configuration_id.ConfigurationId"
    """A unique identifier for this capability within the extension's configuration."""
    purpose: "capo_cloudextensions.types.description_256.Description_256"
    """A description of why the extension needs this capability and how it will be used."""
    required: NotRequired["bool"]
    """Whether this capability is mandatory for the extension to function. Defaults to false."""
    definition: "capo_cloudextensions.types.capability_definition.CapabilityDefinition"
    """The type-specific details of the requested capability."""


# --- restJson1 ser/de ---
def serialize_json(value: Capability) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["purpose"] = value["purpose"]
    if "required" in value:
        out["required"] = value["required"]
    import capo_cloudextensions.types.capability_definition

    out["definition"] = capo_cloudextensions.types.capability_definition.serialize_json(
        value["definition"]
    )
    return out


def deserialize_json(data: dict) -> Capability:
    out: Capability = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("purpose") is not None:
        out["purpose"] = data["purpose"]
    else:
        out["purpose"] = ""
    if data.get("required") is not None:
        out["required"] = data["required"]
    if data.get("definition") is not None:
        import capo_cloudextensions.types.capability_definition

        out["definition"] = (
            capo_cloudextensions.types.capability_definition.deserialize_json(
                data["definition"]
            )
        )
    else:
        out["definition"] = {"$unknown": {"name": ""}}
    return out
