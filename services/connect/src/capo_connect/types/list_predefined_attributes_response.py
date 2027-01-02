"""Generated from Smithy shape ``com.amazonaws.connect#ListPredefinedAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.predefined_attribute_summary_list


class ListPredefinedAttributesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    predefined_attribute_summary_list: NotRequired[
        "capo_connect.types.predefined_attribute_summary_list.PredefinedAttributeSummaryList"
    ]
    """<p>Summary of the predefined attributes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPredefinedAttributesResponse:
    out: ListPredefinedAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PredefinedAttributeSummaryList") is not None:
        import capo_connect.types.predefined_attribute_summary_list

        out["predefined_attribute_summary_list"] = (
            capo_connect.types.predefined_attribute_summary_list._deserialize_json(
                data["PredefinedAttributeSummaryList"]
            )
        )
    return out
