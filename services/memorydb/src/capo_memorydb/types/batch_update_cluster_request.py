"""Generated from Smithy shape ``com.amazonaws.memorydb#BatchUpdateClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.cluster_name_list
    import capo_memorydb.types.service_update_request


class BatchUpdateClusterRequest(TypedDict, closed=True):
    cluster_names: "capo_memorydb.types.cluster_name_list.ClusterNameList"
    """<p>The cluster names to apply the updates.</p>"""
    service_update: NotRequired[
        "capo_memorydb.types.service_update_request.ServiceUpdateRequest"
    ]
    """<p>The unique ID of the service update</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchUpdateClusterRequest) -> dict:
    out: dict = {}
    import capo_memorydb.types.cluster_name_list

    out["ClusterNames"] = capo_memorydb.types.cluster_name_list._serialize_aws_json_1_1(
        value["cluster_names"]
    )
    if "service_update" in value:
        import capo_memorydb.types.service_update_request

        out["ServiceUpdate"] = (
            capo_memorydb.types.service_update_request._serialize_aws_json_1_1(
                value["service_update"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchUpdateClusterRequest) -> dict:
    out: dict = {}
    import capo_memorydb.types.cluster_name_list

    out["ClusterNames"] = capo_memorydb.types.cluster_name_list._serialize_cbor(
        value["cluster_names"]
    )
    if "service_update" in value:
        import capo_memorydb.types.service_update_request

        out["ServiceUpdate"] = (
            capo_memorydb.types.service_update_request._serialize_cbor(
                value["service_update"]
            )
        )
    return out
