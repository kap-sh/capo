"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#SearchField``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.search_field_key
    import capo_chime_sdk_messaging.types.search_field_operator
    import capo_chime_sdk_messaging.types.search_field_values


class SearchField(TypedDict, closed=True):
    key: "capo_chime_sdk_messaging.types.search_field_key.SearchFieldKey"
    """<p>An <code>enum</code> value that indicates the key to search the channel on. <code>MEMBERS</code> allows you to search channels based on memberships. You can use it with the <code>EQUALS</code> operator to get channels whose memberships are equal to the specified values, and with the <code>INCLUDES</code> operator to get channels whose memberships include the specified values.</p>"""
    values: "capo_chime_sdk_messaging.types.search_field_values.SearchFieldValues"
    """<p>The values that you want to search for, a list of strings. The values must be <code>AppInstanceUserArns</code> specified as a list of strings.</p> <note> <p>This operation isn't supported for <code>AppInstanceUsers</code> with a large number of memberships.</p> </note>"""
    operator: "capo_chime_sdk_messaging.types.search_field_operator.SearchFieldOperator"
    """<p>The operator used to compare field values, currently <code>EQUALS</code> or <code>INCLUDES</code>. Use the <code>EQUALS</code> operator to find channels whose memberships equal the specified values. Use the <code>INCLUDES</code> operator to find channels whose memberships include the specified values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchField) -> dict:
    out: dict = {}
    import capo_chime_sdk_messaging.types.search_field_key

    out["Key"] = capo_chime_sdk_messaging.types.search_field_key._serialize_json(
        value["key"]
    )
    import capo_chime_sdk_messaging.types.search_field_values

    out["Values"] = capo_chime_sdk_messaging.types.search_field_values._serialize_json(
        value["values"]
    )
    import capo_chime_sdk_messaging.types.search_field_operator

    out["Operator"] = (
        capo_chime_sdk_messaging.types.search_field_operator._serialize_json(
            value["operator"]
        )
    )
    return out
