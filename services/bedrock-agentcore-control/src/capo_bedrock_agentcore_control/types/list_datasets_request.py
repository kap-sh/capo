"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListDatasetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.list_datasets_filter


class ListDatasetsRequest(TypedDict, closed=True):
    filter: NotRequired[
        "capo_bedrock_agentcore_control.types.list_datasets_filter.ListDatasetsFilter"
    ]
    """<p> A filter to apply to the datasets. </p>"""
    next_token: NotRequired["str"]
    """<p> The token for the next page of results. </p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of datasets to return per page. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDatasetsRequest) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_bedrock_agentcore_control.types.list_datasets_filter

        out["filter"] = (
            capo_bedrock_agentcore_control.types.list_datasets_filter._serialize_json(
                value["filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
