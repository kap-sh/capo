"""Generated from Smithy shape ``com.amazonaws.greengrass#ListConnectorDefinitionVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_version_information
    import capo_greengrass.types.__string


class ListConnectorDefinitionVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""
    versions: NotRequired[
        "capo_greengrass.types.__list_of_version_information.__listOfVersionInformation"
    ]
    """Information about a version."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorDefinitionVersionsResponse:
    out: ListConnectorDefinitionVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Versions") is not None:
        import capo_greengrass.types.__list_of_version_information

        out["versions"] = (
            capo_greengrass.types.__list_of_version_information._deserialize_json(
                data["Versions"]
            )
        )
    return out
