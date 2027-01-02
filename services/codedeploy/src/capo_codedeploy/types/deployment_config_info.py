"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeploymentConfigInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.compute_platform
    import capo_codedeploy.types.deployment_config_id
    import capo_codedeploy.types.deployment_config_name
    import capo_codedeploy.types.minimum_healthy_hosts
    import capo_codedeploy.types.timestamp
    import capo_codedeploy.types.traffic_routing_config
    import capo_codedeploy.types.zonal_config


class DeploymentConfigInfo(TypedDict, closed=True):
    deployment_config_id: NotRequired[
        "capo_codedeploy.types.deployment_config_id.DeploymentConfigId"
    ]
    """<p>The deployment configuration ID.</p>"""
    deployment_config_name: NotRequired[
        "capo_codedeploy.types.deployment_config_name.DeploymentConfigName"
    ]
    """<p>The deployment configuration name.</p>"""
    minimum_healthy_hosts: NotRequired[
        "capo_codedeploy.types.minimum_healthy_hosts.MinimumHealthyHosts"
    ]
    """<p>Information about the number or percentage of minimum healthy instances.</p>"""
    create_time: NotRequired["capo_codedeploy.types.timestamp.Timestamp"]
    """<p>The time at which the deployment configuration was created.</p>"""
    compute_platform: NotRequired[
        "capo_codedeploy.types.compute_platform.ComputePlatform"
    ]
    """<p>The destination platform type for the deployment (<code>Lambda</code>, <code>Server</code>, or <code>ECS</code>).</p>"""
    traffic_routing_config: NotRequired[
        "capo_codedeploy.types.traffic_routing_config.TrafficRoutingConfig"
    ]
    """<p>The configuration that specifies how the deployment traffic is routed. Used for deployments with a Lambda or Amazon ECS compute platform only.</p>"""
    zonal_config: NotRequired["capo_codedeploy.types.zonal_config.ZonalConfig"]
    """<p>Information about a zonal configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploymentConfigInfo:
    out: DeploymentConfigInfo = {}  # type: ignore[typeddict-item]
    if data.get("deploymentConfigId") is not None:
        out["deployment_config_id"] = data["deploymentConfigId"]
    if data.get("deploymentConfigName") is not None:
        out["deployment_config_name"] = data["deploymentConfigName"]
    if data.get("minimumHealthyHosts") is not None:
        import capo_codedeploy.types.minimum_healthy_hosts

        out["minimum_healthy_hosts"] = (
            capo_codedeploy.types.minimum_healthy_hosts._deserialize_aws_json_1_1(
                data["minimumHealthyHosts"]
            )
        )
    if data.get("createTime") is not None:
        import capo_codedeploy.types.timestamp

        out["create_time"] = capo_codedeploy.types.timestamp._deserialize_aws_json_1_1(
            data["createTime"]
        )
    if data.get("computePlatform") is not None:
        import capo_codedeploy.types.compute_platform

        out["compute_platform"] = (
            capo_codedeploy.types.compute_platform._deserialize_aws_json_1_1(
                data["computePlatform"]
            )
        )
    if data.get("trafficRoutingConfig") is not None:
        import capo_codedeploy.types.traffic_routing_config

        out["traffic_routing_config"] = (
            capo_codedeploy.types.traffic_routing_config._deserialize_aws_json_1_1(
                data["trafficRoutingConfig"]
            )
        )
    if data.get("zonalConfig") is not None:
        import capo_codedeploy.types.zonal_config

        out["zonal_config"] = (
            capo_codedeploy.types.zonal_config._deserialize_aws_json_1_1(
                data["zonalConfig"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeploymentConfigInfo:
    out: DeploymentConfigInfo = {}  # type: ignore[typeddict-item]
    if data.get("deploymentConfigId") is not None:
        out["deployment_config_id"] = data["deploymentConfigId"]
    if data.get("deploymentConfigName") is not None:
        out["deployment_config_name"] = data["deploymentConfigName"]
    if data.get("minimumHealthyHosts") is not None:
        import capo_codedeploy.types.minimum_healthy_hosts

        out["minimum_healthy_hosts"] = (
            capo_codedeploy.types.minimum_healthy_hosts._deserialize_cbor(
                data["minimumHealthyHosts"]
            )
        )
    if data.get("createTime") is not None:
        import capo_codedeploy.types.timestamp

        out["create_time"] = capo_codedeploy.types.timestamp._deserialize_cbor(
            data["createTime"]
        )
    if data.get("computePlatform") is not None:
        import capo_codedeploy.types.compute_platform

        out["compute_platform"] = (
            capo_codedeploy.types.compute_platform._deserialize_cbor(
                data["computePlatform"]
            )
        )
    if data.get("trafficRoutingConfig") is not None:
        import capo_codedeploy.types.traffic_routing_config

        out["traffic_routing_config"] = (
            capo_codedeploy.types.traffic_routing_config._deserialize_cbor(
                data["trafficRoutingConfig"]
            )
        )
    if data.get("zonalConfig") is not None:
        import capo_codedeploy.types.zonal_config

        out["zonal_config"] = capo_codedeploy.types.zonal_config._deserialize_cbor(
            data["zonalConfig"]
        )
    return out
