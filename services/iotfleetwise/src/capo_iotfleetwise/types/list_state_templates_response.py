"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#ListStateTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.next_token
    import capo_iotfleetwise.types.state_template_summaries


class ListStateTemplatesResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iotfleetwise.types.state_template_summaries.StateTemplateSummaries"
    ]
    """<p>A list of information about each state template.</p>"""
    next_token: NotRequired["capo_iotfleetwise.types.next_token.nextToken"]
    """<p> The token to retrieve the next set of results, or <code>null</code> if there are no more results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListStateTemplatesResponse:
    out: ListStateTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iotfleetwise.types.state_template_summaries

        out["summaries"] = (
            capo_iotfleetwise.types.state_template_summaries._deserialize_aws_json_1_0(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
