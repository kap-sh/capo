"""Generated from Smithy shape ``com.amazonaws.macie2#SearchResourcesCriteriaBlock``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_search_resources_criteria

SearchResourcesCriteriaBlock = TypedDict(
    "SearchResourcesCriteriaBlock",
    {
        "and": NotRequired[
            "capo_macie2.types.__list_of_search_resources_criteria.__listOfSearchResourcesCriteria"
        ],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: SearchResourcesCriteriaBlock) -> dict:
    out: dict = {}
    if "and" in value:
        import capo_macie2.types.__list_of_search_resources_criteria

        out["and"] = (
            capo_macie2.types.__list_of_search_resources_criteria._serialize_json(
                value["and"]
            )
        )
    return out
