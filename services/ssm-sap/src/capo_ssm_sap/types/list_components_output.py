"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListComponentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.component_summary_list
    import capo_ssm_sap.types.next_token


class ListComponentsOutput(TypedDict, closed=True):
    components: NotRequired[
        "capo_ssm_sap.types.component_summary_list.ComponentSummaryList"
    ]
    """<p>List of components registered with AWS System Manager for SAP.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListComponentsOutput:
    out: ListComponentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Components") is not None:
        import capo_ssm_sap.types.component_summary_list

        out["components"] = capo_ssm_sap.types.component_summary_list._deserialize_json(
            data["Components"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
