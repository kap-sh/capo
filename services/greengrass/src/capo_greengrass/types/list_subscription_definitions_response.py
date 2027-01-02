"""Generated from Smithy shape ``com.amazonaws.greengrass#ListSubscriptionDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_definition_information
    import capo_greengrass.types.__string


class ListSubscriptionDefinitionsResponse(TypedDict, closed=True):
    definitions: NotRequired[
        "capo_greengrass.types.__list_of_definition_information.__listOfDefinitionInformation"
    ]
    """Information about a definition."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubscriptionDefinitionsResponse:
    out: ListSubscriptionDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Definitions") is not None:
        import capo_greengrass.types.__list_of_definition_information

        out["definitions"] = (
            capo_greengrass.types.__list_of_definition_information._deserialize_json(
                data["Definitions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
