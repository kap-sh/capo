"""Generated from Smithy shape ``com.amazonaws.connect#ControlPlaneTagFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_and_condition_list
    import capo_connect.types.tag_condition
    import capo_connect.types.tag_or_condition_list


class ControlPlaneTagFilter(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.tag_or_condition_list.TagOrConditionList"
    ]
    """<p>A list of conditions which would be applied together with an <code>OR</code> condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.tag_and_condition_list.TagAndConditionList"
    ]
    """<p>A list of conditions which would be applied together with an <code>AND</code> condition.</p>"""
    tag_condition: NotRequired["capo_connect.types.tag_condition.TagCondition"]
    """<p>A leaf node condition which can be used to specify a tag condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ControlPlaneTagFilter) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.tag_or_condition_list

        out["OrConditions"] = capo_connect.types.tag_or_condition_list._serialize_json(
            value["or_conditions"]
        )
    if "and_conditions" in value:
        import capo_connect.types.tag_and_condition_list

        out["AndConditions"] = (
            capo_connect.types.tag_and_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "tag_condition" in value:
        import capo_connect.types.tag_condition

        out["TagCondition"] = capo_connect.types.tag_condition._serialize_json(
            value["tag_condition"]
        )
    return out
