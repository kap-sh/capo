"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.service_update_status
    import capo_memorydb.types.service_update_type
    import capo_memorydb.types.string
    import capo_memorydb.types.t_stamp


class ServiceUpdate(TypedDict, closed=True):
    cluster_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the cluster to which the service update applies</p>"""
    service_update_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The unique ID of the service update</p>"""
    release_date: NotRequired["capo_memorydb.types.t_stamp.TStamp"]
    """<p>The date when the service update is initially available</p>"""
    description: NotRequired["capo_memorydb.types.string.String"]
    """<p>Provides details of the service update</p>"""
    status: NotRequired["capo_memorydb.types.service_update_status.ServiceUpdateStatus"]
    """<p>The status of the service update</p>"""
    type: NotRequired["capo_memorydb.types.service_update_type.ServiceUpdateType"]
    """<p>Reflects the nature of the service update</p>"""
    engine: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the engine for which a service update is available.</p>"""
    nodes_updated: NotRequired["capo_memorydb.types.string.String"]
    """<p>A list of nodes updated by the service update</p>"""
    auto_update_start_date: NotRequired["capo_memorydb.types.t_stamp.TStamp"]
    """<p>The date at which the service update will be automatically applied</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceUpdate:
    out: ServiceUpdate = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("ServiceUpdateName") is not None:
        out["service_update_name"] = data["ServiceUpdateName"]
    if data.get("ReleaseDate") is not None:
        import capo_memorydb.types.t_stamp

        out["release_date"] = capo_memorydb.types.t_stamp._deserialize_aws_json_1_1(
            data["ReleaseDate"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_memorydb.types.service_update_status

        out["status"] = (
            capo_memorydb.types.service_update_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Type") is not None:
        import capo_memorydb.types.service_update_type

        out["type"] = capo_memorydb.types.service_update_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("NodesUpdated") is not None:
        out["nodes_updated"] = data["NodesUpdated"]
    if data.get("AutoUpdateStartDate") is not None:
        import capo_memorydb.types.t_stamp

        out["auto_update_start_date"] = (
            capo_memorydb.types.t_stamp._deserialize_aws_json_1_1(
                data["AutoUpdateStartDate"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ServiceUpdate:
    out: ServiceUpdate = {}  # type: ignore[typeddict-item]
    if data.get("ClusterName") is not None:
        out["cluster_name"] = data["ClusterName"]
    if data.get("ServiceUpdateName") is not None:
        out["service_update_name"] = data["ServiceUpdateName"]
    if data.get("ReleaseDate") is not None:
        import capo_memorydb.types.t_stamp

        out["release_date"] = capo_memorydb.types.t_stamp._deserialize_cbor(
            data["ReleaseDate"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_memorydb.types.service_update_status

        out["status"] = capo_memorydb.types.service_update_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_memorydb.types.service_update_type

        out["type"] = capo_memorydb.types.service_update_type._deserialize_cbor(
            data["Type"]
        )
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("NodesUpdated") is not None:
        out["nodes_updated"] = data["NodesUpdated"]
    if data.get("AutoUpdateStartDate") is not None:
        import capo_memorydb.types.t_stamp

        out["auto_update_start_date"] = capo_memorydb.types.t_stamp._deserialize_cbor(
            data["AutoUpdateStartDate"]
        )
    return out
