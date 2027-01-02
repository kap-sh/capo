"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageTemplateFilterField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.message_template_filter_operator
    import capo_qconnect.types.message_template_filter_value_list
    import capo_qconnect.types.non_empty_string


class MessageTemplateFilterField(TypedDict, closed=True):
    name: "capo_qconnect.types.non_empty_string.NonEmptyString"
    """<p>The name of the attribute field to filter the message templates by.</p>"""
    values: NotRequired[
        "capo_qconnect.types.message_template_filter_value_list.MessageTemplateFilterValueList"
    ]
    """<p>The values of attribute field to filter the message template by.</p>"""
    operator: "capo_qconnect.types.message_template_filter_operator.MessageTemplateFilterOperator"
    """<p>The operator to use for filtering.</p>"""
    include_no_existence: NotRequired["bool"]
    """<p>Whether to treat null value as a match for the attribute field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageTemplateFilterField) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "values" in value:
        import capo_qconnect.types.message_template_filter_value_list

        out["values"] = (
            capo_qconnect.types.message_template_filter_value_list._serialize_json(
                value["values"]
            )
        )
    out["operator"] = value["operator"]
    if "include_no_existence" in value:
        out["includeNoExistence"] = value["include_no_existence"]
    return out
