"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluationAttributeCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_evaluation_attribute_comparison_type
    import capo_connect.types.contact_evaluation_attribute_key
    import capo_connect.types.contact_evaluation_attribute_value


class ContactEvaluationAttributeCondition(TypedDict, closed=True):
    attribute_key: NotRequired[
        "capo_connect.types.contact_evaluation_attribute_key.ContactEvaluationAttributeKey"
    ]
    """<p>The key of the attribute.</p>"""
    attribute_value: NotRequired[
        "capo_connect.types.contact_evaluation_attribute_value.ContactEvaluationAttributeValue"
    ]
    """<p>The value of the attribute.</p>"""
    comparison_type: NotRequired[
        "capo_connect.types.contact_evaluation_attribute_comparison_type.ContactEvaluationAttributeComparisonType"
    ]
    """<p>The comparison type for the condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactEvaluationAttributeCondition) -> dict:
    out: dict = {}
    if "attribute_key" in value:
        import capo_connect.types.contact_evaluation_attribute_key

        out["AttributeKey"] = (
            capo_connect.types.contact_evaluation_attribute_key._serialize_json(
                value["attribute_key"]
            )
        )
    if "attribute_value" in value:
        import capo_connect.types.contact_evaluation_attribute_value

        out["AttributeValue"] = (
            capo_connect.types.contact_evaluation_attribute_value._serialize_json(
                value["attribute_value"]
            )
        )
    if "comparison_type" in value:
        import capo_connect.types.contact_evaluation_attribute_comparison_type

        out["ComparisonType"] = (
            capo_connect.types.contact_evaluation_attribute_comparison_type._serialize_json(
                value["comparison_type"]
            )
        )
    return out
