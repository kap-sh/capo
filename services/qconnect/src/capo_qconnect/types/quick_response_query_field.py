"""Generated from Smithy shape ``com.amazonaws.qconnect#QuickResponseQueryField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.priority
    import capo_qconnect.types.quick_response_query_operator
    import capo_qconnect.types.quick_response_query_value_list


class QuickResponseQueryField(TypedDict, closed=True):
    name: "capo_qconnect.types.non_empty_string.NonEmptyString"
    """<p>The name of the attribute to query the quick responses by.</p>"""
    values: "capo_qconnect.types.quick_response_query_value_list.QuickResponseQueryValueList"
    """<p>The values of the attribute to query the quick responses by.</p>"""
    operator: (
        "capo_qconnect.types.quick_response_query_operator.QuickResponseQueryOperator"
    )
    """<p>The operator to use for matching attribute field values in the query.</p>"""
    allow_fuzziness: NotRequired["bool"]
    """<p>Whether the query expects only exact matches on the attribute field values. The results of the query will only include exact matches if this parameter is set to false.</p>"""
    priority: NotRequired["capo_qconnect.types.priority.Priority"]
    """<p>The importance of the attribute field when calculating query result relevancy scores. The value set for this parameter affects the ordering of search results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuickResponseQueryField) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_qconnect.types.quick_response_query_value_list

    out["values"] = capo_qconnect.types.quick_response_query_value_list._serialize_json(
        value["values"]
    )
    out["operator"] = value["operator"]
    if "allow_fuzziness" in value:
        out["allowFuzziness"] = value["allow_fuzziness"]
    if "priority" in value:
        out["priority"] = value["priority"]
    return out
