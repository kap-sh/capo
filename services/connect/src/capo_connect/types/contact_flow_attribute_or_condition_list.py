"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowAttributeOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_attribute_and_condition

ContactFlowAttributeOrConditionList: TypeAlias = list[
    "capo_connect.types.contact_flow_attribute_and_condition.ContactFlowAttributeAndCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactFlowAttributeOrConditionList) -> list:
    import capo_connect.types.contact_flow_attribute_and_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.contact_flow_attribute_and_condition._serialize_json(
                item
            )
        )
    return out
