"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeLookupTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.lookup_tables
    import capo_cloudwatch_logs.types.next_token


class DescribeLookupTablesResponse(TypedDict, closed=True):
    lookup_tables: NotRequired["capo_cloudwatch_logs.types.lookup_tables.LookupTables"]
    """<p>An array of structures, where each structure contains metadata about one lookup table.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLookupTablesResponse:
    out: DescribeLookupTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("lookupTables") is not None:
        import capo_cloudwatch_logs.types.lookup_tables

        out["lookup_tables"] = (
            capo_cloudwatch_logs.types.lookup_tables._deserialize_aws_json_1_1(
                data["lookupTables"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
