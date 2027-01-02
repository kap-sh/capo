"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateSearchExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_filter_field_list
    import capo_qconnect.types.message_template_order_field
    import capo_qconnect.types.message_template_query_field_list


class MessageTemplateSearchExpression(TypedDict, closed=True):
    queries: NotRequired[
        "capo_qconnect.types.message_template_query_field_list.MessageTemplateQueryFieldList"
    ]
    """<p>The message template query expressions.</p>"""
    filters: NotRequired[
        "capo_qconnect.types.message_template_filter_field_list.MessageTemplateFilterFieldList"
    ]
    """<p>The configuration of filtering rules applied to message template query results.</p>"""
    order_on_field: NotRequired[
        "capo_qconnect.types.message_template_order_field.MessageTemplateOrderField"
    ]
    """<p>The message template attribute fields on which the query results are ordered.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTemplateSearchExpression) -> dict:
    out: dict = {}
    if "queries" in value:
        import capo_qconnect.types.message_template_query_field_list

        out["queries"] = (
            capo_qconnect.types.message_template_query_field_list._serialize_json(
                value["queries"]
            )
        )
    if "filters" in value:
        import capo_qconnect.types.message_template_filter_field_list

        out["filters"] = (
            capo_qconnect.types.message_template_filter_field_list._serialize_json(
                value["filters"]
            )
        )
    if "order_on_field" in value:
        import capo_qconnect.types.message_template_order_field

        out["orderOnField"] = (
            capo_qconnect.types.message_template_order_field._serialize_json(
                value["order_on_field"]
            )
        )
    return out
