"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#GetSystemTemplateRevisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.next_token
    import capo_iotthingsgraph.types.system_template_summaries


class GetSystemTemplateRevisionsResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iotthingsgraph.types.system_template_summaries.SystemTemplateSummaries"
    ]
    """<p>An array of objects that contain summary data about the system template revisions.</p>"""
    next_token: NotRequired["capo_iotthingsgraph.types.next_token.NextToken"]
    """<p>The string to specify as <code>nextToken</code> when you request the next page of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSystemTemplateRevisionsResponse:
    out: GetSystemTemplateRevisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iotthingsgraph.types.system_template_summaries

        out["summaries"] = (
            capo_iotthingsgraph.types.system_template_summaries._deserialize_aws_json_1_1(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
