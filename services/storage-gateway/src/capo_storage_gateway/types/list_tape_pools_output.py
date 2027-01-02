"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListTapePoolsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.marker
    import capo_storage_gateway.types.pool_infos


class ListTapePoolsOutput(TypedDict, closed=True):
    pool_infos: NotRequired["capo_storage_gateway.types.pool_infos.PoolInfos"]
    """<p>An array of <code>PoolInfo</code> objects, where each object describes a single custom tape pool. If there are no custom tape pools, the <code>PoolInfos</code> is an empty array. </p>"""
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>A string that indicates the position at which to begin the returned list of tape pools. Use the marker in your next request to continue pagination of tape pools. If there are no more tape pools to list, this element does not appear in the response body. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTapePoolsOutput:
    out: ListTapePoolsOutput = {}  # type: ignore[typeddict-item]
    if data.get("PoolInfos") is not None:
        import capo_storage_gateway.types.pool_infos

        out["pool_infos"] = (
            capo_storage_gateway.types.pool_infos._deserialize_aws_json_1_1(
                data["PoolInfos"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
