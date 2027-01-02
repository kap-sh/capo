"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowSearchCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_search_condition_list
    import capo_connect.types.contact_flow_state
    import capo_connect.types.contact_flow_status
    import capo_connect.types.contact_flow_type
    import capo_connect.types.string_condition


class ContactFlowSearchCriteria(TypedDict, closed=True):
    or_conditions: NotRequired[
        "capo_connect.types.contact_flow_search_condition_list.ContactFlowSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an <code>OR</code> condition.</p>"""
    and_conditions: NotRequired[
        "capo_connect.types.contact_flow_search_condition_list.ContactFlowSearchConditionList"
    ]
    """<p>A list of conditions which would be applied together with an <code>AND</code> condition.</p>"""
    string_condition: NotRequired["capo_connect.types.string_condition.StringCondition"]
    type_condition: NotRequired["capo_connect.types.contact_flow_type.ContactFlowType"]
    """<p>The type of flow.</p>"""
    state_condition: NotRequired[
        "capo_connect.types.contact_flow_state.ContactFlowState"
    ]
    """<p>The state of the flow.</p>"""
    status_condition: NotRequired[
        "capo_connect.types.contact_flow_status.ContactFlowStatus"
    ]
    """<p>The status of the flow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactFlowSearchCriteria) -> dict:
    out: dict = {}
    if "or_conditions" in value:
        import capo_connect.types.contact_flow_search_condition_list

        out["OrConditions"] = (
            capo_connect.types.contact_flow_search_condition_list._serialize_json(
                value["or_conditions"]
            )
        )
    if "and_conditions" in value:
        import capo_connect.types.contact_flow_search_condition_list

        out["AndConditions"] = (
            capo_connect.types.contact_flow_search_condition_list._serialize_json(
                value["and_conditions"]
            )
        )
    if "string_condition" in value:
        import capo_connect.types.string_condition

        out["StringCondition"] = capo_connect.types.string_condition._serialize_json(
            value["string_condition"]
        )
    if "type_condition" in value:
        import capo_connect.types.contact_flow_type

        out["TypeCondition"] = capo_connect.types.contact_flow_type._serialize_json(
            value["type_condition"]
        )
    if "state_condition" in value:
        import capo_connect.types.contact_flow_state

        out["StateCondition"] = capo_connect.types.contact_flow_state._serialize_json(
            value["state_condition"]
        )
    if "status_condition" in value:
        import capo_connect.types.contact_flow_status

        out["StatusCondition"] = capo_connect.types.contact_flow_status._serialize_json(
            value["status_condition"]
        )
    return out
