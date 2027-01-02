"""Generated from Smithy shape ``com.amazonaws.mgn#SourceServer``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.application_id
    import capo_mgn.types.arn
    import capo_mgn.types.bounded_string
    import capo_mgn.types.data_replication_info
    import capo_mgn.types.launched_instance
    import capo_mgn.types.life_cycle
    import capo_mgn.types.replication_type
    import capo_mgn.types.source_properties
    import capo_mgn.types.source_server_connector_action
    import capo_mgn.types.source_server_id
    import capo_mgn.types.tags_map
    import capo_mgn.types.user_provided_id
    import capo_mgn.types.vcenter_client_id


class SourceServer(TypedDict, closed=True):
    source_server_id: NotRequired["capo_mgn.types.source_server_id.SourceServerID"]
    """<p>Source server ID.</p>"""
    arn: NotRequired["capo_mgn.types.arn.ARN"]
    """<p>Source server ARN.</p>"""
    is_archived: NotRequired["bool"]
    """<p>Source server archived status.</p>"""
    tags: NotRequired["capo_mgn.types.tags_map.TagsMap"]
    """<p>Source server Tags.</p>"""
    launched_instance: NotRequired["capo_mgn.types.launched_instance.LaunchedInstance"]
    """<p>Source server launched instance.</p>"""
    data_replication_info: NotRequired[
        "capo_mgn.types.data_replication_info.DataReplicationInfo"
    ]
    """<p>Source server data replication info.</p>"""
    life_cycle: NotRequired["capo_mgn.types.life_cycle.LifeCycle"]
    """<p>Source server lifecycle state.</p>"""
    source_properties: NotRequired["capo_mgn.types.source_properties.SourceProperties"]
    """<p>Source server properties.</p>"""
    replication_type: NotRequired["capo_mgn.types.replication_type.ReplicationType"]
    """<p>Source server replication type.</p>"""
    vcenter_client_id: NotRequired["capo_mgn.types.vcenter_client_id.VcenterClientID"]
    """<p>Source server vCenter client id.</p>"""
    application_id: NotRequired["capo_mgn.types.application_id.ApplicationID"]
    """<p>Source server application ID.</p>"""
    user_provided_id: NotRequired["capo_mgn.types.user_provided_id.UserProvidedId"]
    """<p>Source server user provided ID.</p>"""
    fqdn_for_action_framework: NotRequired[
        "capo_mgn.types.bounded_string.BoundedString"
    ]
    """<p>Source server fqdn for action framework.</p>"""
    connector_action: NotRequired[
        "capo_mgn.types.source_server_connector_action.SourceServerConnectorAction"
    ]
    """<p>Source Server connector action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceServer:
    out: SourceServer = {}  # type: ignore[typeddict-item]
    if data.get("sourceServerID") is not None:
        out["source_server_id"] = data["sourceServerID"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("isArchived") is not None:
        out["is_archived"] = data["isArchived"]
    if data.get("tags") is not None:
        import capo_mgn.types.tags_map

        out["tags"] = capo_mgn.types.tags_map._deserialize_json(data["tags"])
    if data.get("launchedInstance") is not None:
        import capo_mgn.types.launched_instance

        out["launched_instance"] = capo_mgn.types.launched_instance._deserialize_json(
            data["launchedInstance"]
        )
    if data.get("dataReplicationInfo") is not None:
        import capo_mgn.types.data_replication_info

        out["data_replication_info"] = (
            capo_mgn.types.data_replication_info._deserialize_json(
                data["dataReplicationInfo"]
            )
        )
    if data.get("lifeCycle") is not None:
        import capo_mgn.types.life_cycle

        out["life_cycle"] = capo_mgn.types.life_cycle._deserialize_json(
            data["lifeCycle"]
        )
    if data.get("sourceProperties") is not None:
        import capo_mgn.types.source_properties

        out["source_properties"] = capo_mgn.types.source_properties._deserialize_json(
            data["sourceProperties"]
        )
    if data.get("replicationType") is not None:
        out["replication_type"] = data["replicationType"]
    if data.get("vcenterClientID") is not None:
        out["vcenter_client_id"] = data["vcenterClientID"]
    if data.get("applicationID") is not None:
        out["application_id"] = data["applicationID"]
    if data.get("userProvidedID") is not None:
        out["user_provided_id"] = data["userProvidedID"]
    if data.get("fqdnForActionFramework") is not None:
        out["fqdn_for_action_framework"] = data["fqdnForActionFramework"]
    if data.get("connectorAction") is not None:
        import capo_mgn.types.source_server_connector_action

        out["connector_action"] = (
            capo_mgn.types.source_server_connector_action._deserialize_json(
                data["connectorAction"]
            )
        )
    return out


def _redact_sensitive(value: SourceServer) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
