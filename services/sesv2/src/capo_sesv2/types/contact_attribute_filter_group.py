"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeFilterGroup``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_expressions
    import capo_sesv2.types.contact_attribute_logical_operator


class ContactAttributeFilterGroup(TypedDict, closed=True):
    logical_operator: "capo_sesv2.types.contact_attribute_logical_operator.ContactAttributeLogicalOperator"
    """<p>The operator that combines the expressions of the filter group. If the value is <code>AND</code>, a contact must match every expression. If the value is <code>OR</code>, a contact must match at least one expression.</p>"""
    expressions: (
        "capo_sesv2.types.contact_attribute_expressions.ContactAttributeExpressions"
    )
    """<p>The expressions of the filter group. You can specify from 1 to 30 expressions. The filter can have at most 30 expressions across all of its filter groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeFilterGroup) -> dict:
    out: dict = {}
    import capo_sesv2.types.contact_attribute_logical_operator

    out["LogicalOperator"] = (
        capo_sesv2.types.contact_attribute_logical_operator._serialize_json(
            value["logical_operator"]
        )
    )
    import capo_sesv2.types.contact_attribute_expressions

    out["Expressions"] = capo_sesv2.types.contact_attribute_expressions._serialize_json(
        value["expressions"]
    )
    return out


def _redact_sensitive(value: ContactAttributeFilterGroup) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "expressions" in value:
        import capo_sesv2.types.contact_attribute_expressions

        out["expressions"] = (
            capo_sesv2.types.contact_attribute_expressions._redact_sensitive(
                value["expressions"]
            )
        )
    return out
