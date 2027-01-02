"""Generated from Smithy shape ``com.amazonaws.glue#DistributionData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.bin_edges
    import capo_glue.types.count
    import capo_glue.types.name_string
    import capo_glue.types.nullable_integer


class DistributionData(TypedDict, closed=True):
    bin_edges: NotRequired["capo_glue.types.bin_edges.BinEdges"]
    """<p>The bin edge values for the distribution.</p>"""
    count: NotRequired["capo_glue.types.count.Count"]
    """<p>The frequency count for each bin in the distribution.</p>"""
    data_type: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The data type of the column for the distribution.</p>"""
    null_count: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>The number of rows with a null value in the column. Null values are not included in any bin.</p>"""
    tail_count: NotRequired["capo_glue.types.nullable_integer.NullableInteger"]
    """<p>The number of rows in values that are not included in the bins because they are less frequent than the values returned. Applies only to value distributions.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DistributionData) -> dict:
    out: dict = {}
    if "bin_edges" in value:
        import capo_glue.types.bin_edges

        out["BinEdges"] = capo_glue.types.bin_edges._serialize_aws_json_1_1(
            value["bin_edges"]
        )
    if "count" in value:
        import capo_glue.types.count

        out["Count"] = capo_glue.types.count._serialize_aws_json_1_1(value["count"])
    if "data_type" in value:
        out["DataType"] = value["data_type"]
    if "null_count" in value:
        out["NullCount"] = value["null_count"]
    if "tail_count" in value:
        out["TailCount"] = value["tail_count"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> DistributionData:
    out: DistributionData = {}  # type: ignore[typeddict-item]
    if data.get("BinEdges") is not None:
        import capo_glue.types.bin_edges

        out["bin_edges"] = capo_glue.types.bin_edges._deserialize_aws_json_1_1(
            data["BinEdges"]
        )
    if data.get("Count") is not None:
        import capo_glue.types.count

        out["count"] = capo_glue.types.count._deserialize_aws_json_1_1(data["Count"])
    if data.get("DataType") is not None:
        out["data_type"] = data["DataType"]
    if data.get("NullCount") is not None:
        out["null_count"] = data["NullCount"]
    if data.get("TailCount") is not None:
        out["tail_count"] = data["TailCount"]
    return out
