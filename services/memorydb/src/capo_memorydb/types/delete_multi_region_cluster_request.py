"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteMultiRegionClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class DeleteMultiRegionClusterRequest(TypedDict, closed=True):
    multi_region_cluster_name: "capo_memorydb.types.string.String"
    """<p>The name of the multi-Region cluster to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteMultiRegionClusterRequest) -> dict:
    out: dict = {}
    out["MultiRegionClusterName"] = value["multi_region_cluster_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteMultiRegionClusterRequest) -> dict:
    out: dict = {}
    out["MultiRegionClusterName"] = value["multi_region_cluster_name"]
    return out
