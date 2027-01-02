"""Generated from Smithy shape ``com.amazonaws.connect#AttributeAndCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group_condition
    import capo_connect.types.tag_and_condition_list


class AttributeAndCondition(TypedDict, closed=True):
    tag_conditions: NotRequired[
        "capo_connect.types.tag_and_condition_list.TagAndConditionList"
    ]
    """<p>A leaf node condition which can be used to specify a tag condition.</p>"""
    hierarchy_group_condition: NotRequired[
        "capo_connect.types.hierarchy_group_condition.HierarchyGroupCondition"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeAndCondition) -> dict:
    out: dict = {}
    if "tag_conditions" in value:
        import capo_connect.types.tag_and_condition_list

        out["TagConditions"] = (
            capo_connect.types.tag_and_condition_list._serialize_json(
                value["tag_conditions"]
            )
        )
    if "hierarchy_group_condition" in value:
        import capo_connect.types.hierarchy_group_condition

        out["HierarchyGroupCondition"] = (
            capo_connect.types.hierarchy_group_condition._serialize_json(
                value["hierarchy_group_condition"]
            )
        )
    return out
