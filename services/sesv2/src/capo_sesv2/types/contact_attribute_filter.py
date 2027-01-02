"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_filter_groups
    import capo_sesv2.types.contact_attribute_logical_operator


class ContactAttributeFilter(TypedDict, closed=True):
    logical_operator: "capo_sesv2.types.contact_attribute_logical_operator.ContactAttributeLogicalOperator"
    """<p>The operator that combines the filter groups. If the value is <code>AND</code>, a contact must match every filter group. If the value is <code>OR</code>, a contact must match at least one filter group.</p>"""
    filter_groups: (
        "capo_sesv2.types.contact_attribute_filter_groups.ContactAttributeFilterGroups"
    )
    """<p>The filter groups of the filter. You can specify from 1 to 5 filter groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeFilter) -> dict:
    out: dict = {}
    import capo_sesv2.types.contact_attribute_logical_operator

    out["LogicalOperator"] = (
        capo_sesv2.types.contact_attribute_logical_operator._serialize_json(
            value["logical_operator"]
        )
    )
    import capo_sesv2.types.contact_attribute_filter_groups

    out["FilterGroups"] = (
        capo_sesv2.types.contact_attribute_filter_groups._serialize_json(
            value["filter_groups"]
        )
    )
    return out


def _redact_sensitive(value: ContactAttributeFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filter_groups" in value:
        import capo_sesv2.types.contact_attribute_filter_groups

        out["filter_groups"] = (
            capo_sesv2.types.contact_attribute_filter_groups._redact_sensitive(
                value["filter_groups"]
            )
        )
    return out
