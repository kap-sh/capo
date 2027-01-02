"""Generated from Smithy shape ``com.amazonaws.emrcontainers#CreateVirtualClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.boolean
    import capo_emr_containers.types.client_token
    import capo_emr_containers.types.container_provider
    import capo_emr_containers.types.resource_id_string
    import capo_emr_containers.types.resource_name_string
    import capo_emr_containers.types.scheduler_configuration
    import capo_emr_containers.types.tag_map


class CreateVirtualClusterRequest(TypedDict, closed=True):
    name: "capo_emr_containers.types.resource_name_string.ResourceNameString"
    """<p>The specified name of the virtual cluster.</p>"""
    container_provider: "capo_emr_containers.types.container_provider.ContainerProvider"
    """<p>The container provider of the virtual cluster.</p>"""
    client_token: "capo_emr_containers.types.client_token.ClientToken"
    """<p>The client token of the virtual cluster.</p>"""
    tags: NotRequired["capo_emr_containers.types.tag_map.TagMap"]
    """<p>The tags assigned to the virtual cluster.</p>"""
    security_configuration_id: NotRequired[
        "capo_emr_containers.types.resource_id_string.ResourceIdString"
    ]
    """<p>The ID of the security configuration.</p>"""
    session_enabled: NotRequired["capo_emr_containers.types.boolean.Boolean"]
    """<p>Indicates whether the virtual cluster has session support enabled.</p>"""
    scheduler_configuration: NotRequired[
        "capo_emr_containers.types.scheduler_configuration.SchedulerConfiguration"
    ]
    """<p>The scheduler configuration (concurrency and queue limits) to apply to the virtual cluster at creation time. If you omit this field, the service applies a default limit of 1,000 concurrent job runs and does not limit queue depth.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVirtualClusterRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_emr_containers.types.container_provider

    out["containerProvider"] = (
        capo_emr_containers.types.container_provider._serialize_json(
            value["container_provider"]
        )
    )
    out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_emr_containers.types.tag_map

        out["tags"] = capo_emr_containers.types.tag_map._serialize_json(value["tags"])
    if "security_configuration_id" in value:
        out["securityConfigurationId"] = value["security_configuration_id"]
    if "session_enabled" in value:
        out["sessionEnabled"] = value["session_enabled"]
    if "scheduler_configuration" in value:
        import capo_emr_containers.types.scheduler_configuration

        out["schedulerConfiguration"] = (
            capo_emr_containers.types.scheduler_configuration._serialize_json(
                value["scheduler_configuration"]
            )
        )
    return out
