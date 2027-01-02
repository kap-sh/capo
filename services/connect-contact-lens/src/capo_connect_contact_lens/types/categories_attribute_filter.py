"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#CategoriesAttributeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect_contact_lens.types.categories_attribute_and_condition
    import capo_connect_contact_lens.types.categories_attribute_or_condition_list
    import capo_connect_contact_lens.types.tag_condition


class CategoriesAttributeFilter(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect_contact_lens.types.categories_attribute_or_condition_list.CategoriesAttributeOrConditionList"
    ]
    """<p>A list of conditions that the filter evaluates using OR logic. A category segment matches when at least one of the conditions in the list is met.</p>"""
    and_condition: NotRequired[
        "capo_connect_contact_lens.types.categories_attribute_and_condition.CategoriesAttributeAndCondition"
    ]
    """<p>A condition that the filter evaluates using AND logic. A category segment matches only when all of the tag conditions in the condition are met.</p>"""
    tag_condition: NotRequired[
        "capo_connect_contact_lens.types.tag_condition.TagCondition"
    ]
    """<p>A single tag condition that a category segment must match. The category's rule must have the specified tag.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CategoriesAttributeFilter) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect_contact_lens.types.categories_attribute_or_condition_list

        out["OrConditions"] = (
            capo_connect_contact_lens.types.categories_attribute_or_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_condition" in value:
        import capo_connect_contact_lens.types.categories_attribute_and_condition

        out["AndCondition"] = (
            capo_connect_contact_lens.types.categories_attribute_and_condition._serialize_json(
                value["and_condition"]
            )
        )
    if "tag_condition" in value:
        import capo_connect_contact_lens.types.tag_condition

        out["TagCondition"] = (
            capo_connect_contact_lens.types.tag_condition._serialize_json(
                value["tag_condition"]
            )
        )
    return out
