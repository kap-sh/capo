"""Generated from Smithy shape ``com.amazonaws.datazone#ConnectionSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.configurations
    import capo_datazone.types.connection_id
    import capo_datazone.types.connection_name
    import capo_datazone.types.connection_properties_output
    import capo_datazone.types.connection_scope
    import capo_datazone.types.connection_type
    import capo_datazone.types.domain_id
    import capo_datazone.types.domain_unit_id
    import capo_datazone.types.environment_id
    import capo_datazone.types.physical_endpoints
    import capo_datazone.types.project_id


class ConnectionSummary(TypedDict, closed=True):
    configurations: NotRequired["capo_datazone.types.configurations.Configurations"]
    """<p>The configurations of a connection summary.</p>"""
    connection_id: "capo_datazone.types.connection_id.ConnectionId"
    """<p>The ID of a connection.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The domain ID of a connection.</p>"""
    domain_unit_id: "capo_datazone.types.domain_unit_id.DomainUnitId"
    """<p>The domain unit ID of a connection.</p>"""
    environment_id: NotRequired["capo_datazone.types.environment_id.EnvironmentId"]
    """<p>The environment ID of a connection.</p>"""
    name: "capo_datazone.types.connection_name.ConnectionName"
    """<p>The connection name.</p>"""
    physical_endpoints: "capo_datazone.types.physical_endpoints.PhysicalEndpoints"
    """<p>The connection physical endpoints.</p>"""
    project_id: NotRequired["capo_datazone.types.project_id.ProjectId"]
    """<p>The connection project ID.</p>"""
    props: NotRequired[
        "capo_datazone.types.connection_properties_output.ConnectionPropertiesOutput"
    ]
    """<p>The connection props.</p>"""
    type: "capo_datazone.types.connection_type.ConnectionType"
    """<p>The connection type.</p>"""
    scope: NotRequired["capo_datazone.types.connection_scope.ConnectionScope"]
    """<p>The scope of the connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectionSummary:
    out: ConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("configurations") is not None:
        import capo_datazone.types.configurations

        out["configurations"] = capo_datazone.types.configurations._deserialize_json(
            data["configurations"]
        )
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("domainUnitId") is not None:
        out["domain_unit_id"] = data["domainUnitId"]
    else:
        out["domain_unit_id"] = ""
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("physicalEndpoints") is not None:
        import capo_datazone.types.physical_endpoints

        out["physical_endpoints"] = (
            capo_datazone.types.physical_endpoints._deserialize_json(
                data["physicalEndpoints"]
            )
        )
    else:
        out["physical_endpoints"] = []
    if data.get("projectId") is not None:
        out["project_id"] = data["projectId"]
    if data.get("props") is not None:
        import capo_datazone.types.connection_properties_output

        out["props"] = (
            capo_datazone.types.connection_properties_output._deserialize_json(
                data["props"]
            )
        )
    if data.get("type") is not None:
        import capo_datazone.types.connection_type

        out["type"] = capo_datazone.types.connection_type._deserialize_json(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_datazone.types.connection_type.ConnectionType", ""
        )
    if data.get("scope") is not None:
        import capo_datazone.types.connection_scope

        out["scope"] = capo_datazone.types.connection_scope._deserialize_json(
            data["scope"]
        )
    return out


def _redact_sensitive(value: ConnectionSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "physical_endpoints" in value:
        import capo_datazone.types.physical_endpoints

        out["physical_endpoints"] = (
            capo_datazone.types.physical_endpoints._redact_sensitive(
                value["physical_endpoints"]
            )
        )
    if "props" in value:
        import capo_datazone.types.connection_properties_output

        out["props"] = (
            capo_datazone.types.connection_properties_output._redact_sensitive(
                value["props"]
            )
        )
    return out
