"""Generated from Smithy shape ``com.amazonaws.elasticache#UpdateAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_node_update_status_list
    import capo_elasticache.types.node_group_update_status_list
    import capo_elasticache.types.service_update_severity
    import capo_elasticache.types.service_update_status
    import capo_elasticache.types.service_update_type
    import capo_elasticache.types.sla_met
    import capo_elasticache.types.string
    import capo_elasticache.types.t_stamp
    import capo_elasticache.types.update_action_status


class UpdateAction(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the replication group</p>"""
    cache_cluster_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the cache cluster</p>"""
    service_update_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The unique ID of the service update</p>"""
    service_update_release_date: NotRequired["capo_elasticache.types.t_stamp.TStamp"]
    """<p>The date the update is first available</p>"""
    service_update_severity: NotRequired[
        "capo_elasticache.types.service_update_severity.ServiceUpdateSeverity"
    ]
    """<p>The severity of the service update</p>"""
    service_update_status: NotRequired[
        "capo_elasticache.types.service_update_status.ServiceUpdateStatus"
    ]
    """<p>The status of the service update</p>"""
    service_update_recommended_apply_by_date: NotRequired[
        "capo_elasticache.types.t_stamp.TStamp"
    ]
    """<p>The recommended date to apply the service update to ensure compliance. For information on compliance, see <a href="https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/elasticache-compliance.html#elasticache-compliance-self-service">Self-Service Security Updates for Compliance</a>.</p>"""
    service_update_type: NotRequired[
        "capo_elasticache.types.service_update_type.ServiceUpdateType"
    ]
    """<p>Reflects the nature of the service update </p>"""
    update_action_available_date: NotRequired["capo_elasticache.types.t_stamp.TStamp"]
    """<p>The date that the service update is available to a replication group</p>"""
    update_action_status: NotRequired[
        "capo_elasticache.types.update_action_status.UpdateActionStatus"
    ]
    """<p>The status of the update action</p>"""
    nodes_updated: NotRequired["capo_elasticache.types.string.String"]
    """<p>The progress of the service update on the replication group</p>"""
    update_action_status_modified_date: NotRequired[
        "capo_elasticache.types.t_stamp.TStamp"
    ]
    """<p>The date when the UpdateActionStatus was last modified</p>"""
    sla_met: NotRequired["capo_elasticache.types.sla_met.SlaMet"]
    """<p>If yes, all nodes in the replication group have been updated by the recommended apply-by date. If no, at least one node in the replication group have not been updated by the recommended apply-by date. If N/A, the replication group was created after the recommended apply-by date.</p>"""
    node_group_update_status: NotRequired[
        "capo_elasticache.types.node_group_update_status_list.NodeGroupUpdateStatusList"
    ]
    """<p>The status of the service update on the node group</p>"""
    cache_node_update_status: NotRequired[
        "capo_elasticache.types.cache_node_update_status_list.CacheNodeUpdateStatusList"
    ]
    """<p>The status of the service update on the cache node</p>"""
    estimated_update_time: NotRequired["capo_elasticache.types.string.String"]
    """<p>The estimated length of time for the update to complete</p>"""
    engine: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateAction:
    out: UpdateAction = {}  # type: ignore[typeddict-item]
    child_replication_group_id = el.find("ReplicationGroupId")
    if child_replication_group_id is not None:
        out["replication_group_id"] = str(child_replication_group_id.text or "")
    child_cache_cluster_id = el.find("CacheClusterId")
    if child_cache_cluster_id is not None:
        out["cache_cluster_id"] = str(child_cache_cluster_id.text or "")
    child_service_update_name = el.find("ServiceUpdateName")
    if child_service_update_name is not None:
        out["service_update_name"] = str(child_service_update_name.text or "")
    child_service_update_release_date = el.find("ServiceUpdateReleaseDate")
    if child_service_update_release_date is not None:
        import capo_elasticache.types.t_stamp

        out["service_update_release_date"] = (
            capo_elasticache.types.t_stamp._deserialize_query(
                child_service_update_release_date
            )
        )
    child_service_update_severity = el.find("ServiceUpdateSeverity")
    if child_service_update_severity is not None:
        import capo_elasticache.types.service_update_severity

        out["service_update_severity"] = (
            capo_elasticache.types.service_update_severity._deserialize_query(
                child_service_update_severity
            )
        )
    child_service_update_status = el.find("ServiceUpdateStatus")
    if child_service_update_status is not None:
        import capo_elasticache.types.service_update_status

        out["service_update_status"] = (
            capo_elasticache.types.service_update_status._deserialize_query(
                child_service_update_status
            )
        )
    child_service_update_recommended_apply_by_date = el.find(
        "ServiceUpdateRecommendedApplyByDate"
    )
    if child_service_update_recommended_apply_by_date is not None:
        import capo_elasticache.types.t_stamp

        out["service_update_recommended_apply_by_date"] = (
            capo_elasticache.types.t_stamp._deserialize_query(
                child_service_update_recommended_apply_by_date
            )
        )
    child_service_update_type = el.find("ServiceUpdateType")
    if child_service_update_type is not None:
        import capo_elasticache.types.service_update_type

        out["service_update_type"] = (
            capo_elasticache.types.service_update_type._deserialize_query(
                child_service_update_type
            )
        )
    child_update_action_available_date = el.find("UpdateActionAvailableDate")
    if child_update_action_available_date is not None:
        import capo_elasticache.types.t_stamp

        out["update_action_available_date"] = (
            capo_elasticache.types.t_stamp._deserialize_query(
                child_update_action_available_date
            )
        )
    child_update_action_status = el.find("UpdateActionStatus")
    if child_update_action_status is not None:
        import capo_elasticache.types.update_action_status

        out["update_action_status"] = (
            capo_elasticache.types.update_action_status._deserialize_query(
                child_update_action_status
            )
        )
    child_nodes_updated = el.find("NodesUpdated")
    if child_nodes_updated is not None:
        out["nodes_updated"] = str(child_nodes_updated.text or "")
    child_update_action_status_modified_date = el.find("UpdateActionStatusModifiedDate")
    if child_update_action_status_modified_date is not None:
        import capo_elasticache.types.t_stamp

        out["update_action_status_modified_date"] = (
            capo_elasticache.types.t_stamp._deserialize_query(
                child_update_action_status_modified_date
            )
        )
    child_sla_met = el.find("SlaMet")
    if child_sla_met is not None:
        import capo_elasticache.types.sla_met

        out["sla_met"] = capo_elasticache.types.sla_met._deserialize_query(
            child_sla_met
        )
    child_node_group_update_status = el.find("NodeGroupUpdateStatus")
    if child_node_group_update_status is not None:
        import capo_elasticache.types.node_group_update_status_list

        out["node_group_update_status"] = (
            capo_elasticache.types.node_group_update_status_list._deserialize_query(
                child_node_group_update_status
            )
        )
    child_cache_node_update_status = el.find("CacheNodeUpdateStatus")
    if child_cache_node_update_status is not None:
        import capo_elasticache.types.cache_node_update_status_list

        out["cache_node_update_status"] = (
            capo_elasticache.types.cache_node_update_status_list._deserialize_query(
                child_cache_node_update_status
            )
        )
    child_estimated_update_time = el.find("EstimatedUpdateTime")
    if child_estimated_update_time is not None:
        out["estimated_update_time"] = str(child_estimated_update_time.text or "")
    child_engine = el.find("Engine")
    if child_engine is not None:
        out["engine"] = str(child_engine.text or "")
    return out
