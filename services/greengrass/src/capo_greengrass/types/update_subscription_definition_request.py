"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateSubscriptionDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateSubscriptionDefinitionRequest(TypedDict, closed=True):
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""
    subscription_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the subscription definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSubscriptionDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
