"""Generated from Smithy shape ``com.amazonaws.timestreamquery#QueryInsightsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.long
    import capo_timestream_query.types.query_spatial_coverage
    import capo_timestream_query.types.query_temporal_range


class QueryInsightsResponse(TypedDict, closed=True):
    query_spatial_coverage: NotRequired[
        "capo_timestream_query.types.query_spatial_coverage.QuerySpatialCoverage"
    ]
    """<p>Provides insights into the spatial coverage of the query, including the table with sub-optimal (max) spatial pruning. This information can help you identify areas for improvement in your partitioning strategy to enhance spatial pruning. </p>"""
    query_temporal_range: NotRequired[
        "capo_timestream_query.types.query_temporal_range.QueryTemporalRange"
    ]
    """<p>Provides insights into the temporal range of the query, including the table with the largest (max) time range. Following are some of the potential options for optimizing time-based pruning:</p> <ul> <li> <p>Add missing time-predicates.</p> </li> <li> <p>Remove functions around the time predicates.</p> </li> <li> <p>Add time predicates to all the sub-queries.</p> </li> </ul>"""
    query_table_count: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the number of tables in the query.</p>"""
    output_rows: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the total number of rows returned as part of the query result set. You can use this data to validate if the number of rows in the result set have changed as part of the query tuning exercise.</p>"""
    output_bytes: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the size of query result set in bytes. You can use this data to validate if the result set has changed as part of the query tuning exercise.</p>"""
    unload_partition_count: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the partitions created by the <code>Unload</code> operation.</p>"""
    unload_written_rows: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the rows written by the <code>Unload</code> query.</p>"""
    unload_written_bytes: NotRequired["capo_timestream_query.types.long.Long"]
    """<p>Indicates the size, in bytes, written by the <code>Unload</code> operation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueryInsightsResponse:
    out: QueryInsightsResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuerySpatialCoverage") is not None:
        import capo_timestream_query.types.query_spatial_coverage

        out["query_spatial_coverage"] = (
            capo_timestream_query.types.query_spatial_coverage._deserialize_aws_json_1_0(
                data["QuerySpatialCoverage"]
            )
        )
    if data.get("QueryTemporalRange") is not None:
        import capo_timestream_query.types.query_temporal_range

        out["query_temporal_range"] = (
            capo_timestream_query.types.query_temporal_range._deserialize_aws_json_1_0(
                data["QueryTemporalRange"]
            )
        )
    if data.get("QueryTableCount") is not None:
        out["query_table_count"] = data["QueryTableCount"]
    if data.get("OutputRows") is not None:
        out["output_rows"] = data["OutputRows"]
    if data.get("OutputBytes") is not None:
        out["output_bytes"] = data["OutputBytes"]
    if data.get("UnloadPartitionCount") is not None:
        out["unload_partition_count"] = data["UnloadPartitionCount"]
    if data.get("UnloadWrittenRows") is not None:
        out["unload_written_rows"] = data["UnloadWrittenRows"]
    if data.get("UnloadWrittenBytes") is not None:
        out["unload_written_bytes"] = data["UnloadWrittenBytes"]
    return out
