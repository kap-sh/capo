"""Generated from Smithy shape ``com.amazonaws.greengrass#GetSubscriptionDefinitionVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.subscription_definition_version


class GetSubscriptionDefinitionVersionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the subscription definition version."""
    creation_timestamp: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the subscription definition version was created."""
    definition: NotRequired[
        "capo_greengrass.types.subscription_definition_version.SubscriptionDefinitionVersion"
    ]
    """Information about the subscription definition version."""
    id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the subscription definition version."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""
    version: NotRequired["capo_greengrass.types.__string.__string"]
    """The version of the subscription definition version."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSubscriptionDefinitionVersionResponse:
    out: GetSubscriptionDefinitionVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationTimestamp") is not None:
        out["creation_timestamp"] = data["CreationTimestamp"]
    if data.get("Definition") is not None:
        import capo_greengrass.types.subscription_definition_version

        out["definition"] = (
            capo_greengrass.types.subscription_definition_version._deserialize_json(
                data["Definition"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
