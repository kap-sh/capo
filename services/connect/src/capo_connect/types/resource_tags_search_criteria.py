"""Generated from Smithy shape ``com.amazonaws.connect#ResourceTagsSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_search_condition


class ResourceTagsSearchCriteria(TypedDict, closed=True):
    tag_search_condition: NotRequired[
        "capo_connect.types.tag_search_condition.TagSearchCondition"
    ]
    """<p>The search criteria to be used to return tags.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTagsSearchCriteria) -> dict:
    out: dict = {}
    if "tag_search_condition" in value:
        import capo_connect.types.tag_search_condition

        out["TagSearchCondition"] = (
            capo_connect.types.tag_search_condition._serialize_json(
                value["tag_search_condition"]
            )
        )
    return out
