"""Generated from Smithy shape ``com.amazonaws.backup#ConditionParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.condition_key
    import capo_backup.types.condition_value


class ConditionParameter(TypedDict, closed=True):
    condition_key: NotRequired["capo_backup.types.condition_key.ConditionKey"]
    """<p>The key in a key-value pair. For example, in the tag <code>Department: Accounting</code>, <code>Department</code> is the key.</p>"""
    condition_value: NotRequired["capo_backup.types.condition_value.ConditionValue"]
    """<p>The value in a key-value pair. For example, in the tag <code>Department: Accounting</code>, <code>Accounting</code> is the value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConditionParameter) -> dict:
    out: dict = {}
    if "condition_key" in value:
        out["ConditionKey"] = value["condition_key"]
    if "condition_value" in value:
        out["ConditionValue"] = value["condition_value"]
    return out


def _deserialize_json(data: dict) -> ConditionParameter:
    out: ConditionParameter = {}  # type: ignore[typeddict-item]
    if data.get("ConditionKey") is not None:
        out["condition_key"] = data["ConditionKey"]
    if data.get("ConditionValue") is not None:
        out["condition_value"] = data["ConditionValue"]
    return out
