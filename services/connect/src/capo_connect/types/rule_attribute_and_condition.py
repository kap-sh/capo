"""Generated from Smithy shape ``com.amazonaws.connect#RuleAttributeAndCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.tag_and_condition_list


class RuleAttributeAndCondition(TypedDict, closed=True):
    tag_conditions: NotRequired[
        "capo_connect.types.tag_and_condition_list.TagAndConditionList"
    ]
    """<p>A list of tag conditions that need to be applied with <code>AND</code> condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RuleAttributeAndCondition) -> dict:
    out: dict = {}
    if "tag_conditions" in value:
        import capo_connect.types.tag_and_condition_list

        out["TagConditions"] = (
            capo_connect.types.tag_and_condition_list._serialize_json(
                value["tag_conditions"]
            )
        )
    return out
