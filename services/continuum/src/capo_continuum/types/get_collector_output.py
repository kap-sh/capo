"""Generated from Smithy shape ``com.amazonaws.continuum#GetCollectorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.collector_arn
    import capo_continuum.types.collector_id
    import capo_continuum.types.collector_status
    import capo_continuum.types.collector_type
    import capo_continuum.types.config_recorder_arn
    import capo_continuum.types.kubernetes_cluster_role_arn
    import capo_continuum.types.tag_map


class GetCollectorOutput(TypedDict, closed=True):
    collector_id: "capo_continuum.types.collector_id.CollectorId"
    """<p>The identifier of the collector.</p>"""
    collector_arn: "capo_continuum.types.collector_arn.CollectorArn"
    """<p>The Amazon Resource Name (ARN) of the collector.</p>"""
    type: "capo_continuum.types.collector_type.CollectorType"
    """<p>The type.</p>"""
    status: "capo_continuum.types.collector_status.CollectorStatus"
    """<p>The current status of the resource.</p>"""
    config_recorder_arn: NotRequired[
        "capo_continuum.types.config_recorder_arn.ConfigRecorderArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the config Recorder.</p>"""
    kubernetes_cluster_role_arn: NotRequired[
        "capo_continuum.types.kubernetes_cluster_role_arn.KubernetesClusterRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the kubernetes Cluster Role.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the resource was last updated.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """The tags on the Collector."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCollectorOutput:
    out: GetCollectorOutput = {}  # type: ignore[typeddict-item]
    if data.get("collectorId") is not None:
        out["collector_id"] = data["collectorId"]
    else:
        out["collector_id"] = ""
    if data.get("collectorArn") is not None:
        out["collector_arn"] = data["collectorArn"]
    else:
        out["collector_arn"] = ""
    if data.get("type") is not None:
        import capo_continuum.types.collector_type

        out["type"] = capo_continuum.types.collector_type._deserialize_json(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_continuum.types.collector_type.CollectorType", ""
        )
    if data.get("status") is not None:
        import capo_continuum.types.collector_status

        out["status"] = capo_continuum.types.collector_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.collector_status.CollectorStatus", ""
        )
    if data.get("configRecorderArn") is not None:
        out["config_recorder_arn"] = data["configRecorderArn"]
    if data.get("k8ClusterRole") is not None:
        out["kubernetes_cluster_role_arn"] = data["k8ClusterRole"]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._deserialize_json(data["tags"])
    return out
