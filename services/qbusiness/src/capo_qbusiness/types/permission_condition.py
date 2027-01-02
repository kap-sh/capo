"""Generated from Smithy shape ``com.amazonaws.qbusiness#PermissionCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.permission_condition_key
    import capo_qbusiness.types.permission_condition_operator
    import capo_qbusiness.types.permission_condition_values


class PermissionCondition(TypedDict, closed=True):
    condition_operator: (
        "capo_qbusiness.types.permission_condition_operator.PermissionConditionOperator"
    )
    """<p>The operator to use for the condition evaluation. This determines how the condition values are compared.</p>"""
    condition_key: (
        "capo_qbusiness.types.permission_condition_key.PermissionConditionKey"
    )
    """<p>The key for the condition. This identifies the attribute that the condition applies to.</p>"""
    condition_values: (
        "capo_qbusiness.types.permission_condition_values.PermissionConditionValues"
    )
    """<p>The values to compare against using the specified condition operator.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionCondition) -> dict:
    out: dict = {}
    import capo_qbusiness.types.permission_condition_operator

    out["conditionOperator"] = (
        capo_qbusiness.types.permission_condition_operator._serialize_json(
            value["condition_operator"]
        )
    )
    out["conditionKey"] = value["condition_key"]
    import capo_qbusiness.types.permission_condition_values

    out["conditionValues"] = (
        capo_qbusiness.types.permission_condition_values._serialize_json(
            value["condition_values"]
        )
    )
    return out
