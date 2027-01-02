"""Generated from Smithy shape ``com.amazonaws.greengrass#ListGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_group_information
    import capo_greengrass.types.__string


class ListGroupsResponse(TypedDict, closed=True):
    groups: NotRequired[
        "capo_greengrass.types.__list_of_group_information.__listOfGroupInformation"
    ]
    """Information about a group."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGroupsResponse:
    out: ListGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_greengrass.types.__list_of_group_information

        out["groups"] = (
            capo_greengrass.types.__list_of_group_information._deserialize_json(
                data["Groups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
