"""Generated from Smithy shape ``com.amazonaws.datapipeline#QueryObjectsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.boolean
    import capo_data_pipeline.types.id_list
    import capo_data_pipeline.types.string


class QueryObjectsOutput(TypedDict, closed=True):
    ids: NotRequired["capo_data_pipeline.types.id_list.idList"]
    """<p>The identifiers that match the query selectors.</p>"""
    marker: NotRequired["capo_data_pipeline.types.string.string"]
    """<p>The starting point for the next page of results. To view the next page of results, call <code>QueryObjects</code> again with this marker value. If the value is null, there are no more results.</p>"""
    has_more_results: "capo_data_pipeline.types.boolean.boolean"
    """<p>Indicates whether there are more results that can be obtained by a subsequent call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QueryObjectsOutput:
    out: QueryObjectsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ids") is not None:
        import capo_data_pipeline.types.id_list

        out["ids"] = capo_data_pipeline.types.id_list._deserialize_aws_json_1_1(
            data["ids"]
        )
    if data.get("marker") is not None:
        out["marker"] = data["marker"]
    if data.get("hasMoreResults") is not None:
        out["has_more_results"] = data["hasMoreResults"]
    else:
        out["has_more_results"] = False
    return out
