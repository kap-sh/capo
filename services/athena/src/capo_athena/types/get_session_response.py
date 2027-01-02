"""Generated from Smithy shape ``com.amazonaws.athena#GetSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.description_string
    import capo_athena.types.engine_configuration
    import capo_athena.types.monitoring_configuration
    import capo_athena.types.name_string
    import capo_athena.types.session_configuration
    import capo_athena.types.session_id
    import capo_athena.types.session_statistics
    import capo_athena.types.session_status
    import capo_athena.types.work_group_name


class GetSessionResponse(TypedDict, closed=True):
    session_id: NotRequired["capo_athena.types.session_id.SessionId"]
    """<p>The session ID.</p>"""
    description: NotRequired["capo_athena.types.description_string.DescriptionString"]
    """<p>The session description.</p>"""
    work_group: NotRequired["capo_athena.types.work_group_name.WorkGroupName"]
    """<p>The workgroup to which the session belongs.</p>"""
    engine_version: NotRequired["capo_athena.types.name_string.NameString"]
    """<p>The engine version used by the session (for example, <code>PySpark engine version 3</code>). You can get a list of engine versions by calling <a>ListEngineVersions</a>.</p>"""
    engine_configuration: NotRequired[
        "capo_athena.types.engine_configuration.EngineConfiguration"
    ]
    """<p>Contains engine configuration information like DPU usage.</p>"""
    notebook_version: NotRequired["capo_athena.types.name_string.NameString"]
    """<p>The notebook version.</p>"""
    monitoring_configuration: NotRequired[
        "capo_athena.types.monitoring_configuration.MonitoringConfiguration"
    ]
    session_configuration: NotRequired[
        "capo_athena.types.session_configuration.SessionConfiguration"
    ]
    """<p>Contains the workgroup configuration information used by the session.</p>"""
    status: NotRequired["capo_athena.types.session_status.SessionStatus"]
    """<p>Contains information about the status of the session.</p>"""
    statistics: NotRequired["capo_athena.types.session_statistics.SessionStatistics"]
    """<p>Contains the DPU execution time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSessionResponse:
    out: GetSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("WorkGroup") is not None:
        out["work_group"] = data["WorkGroup"]
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("EngineConfiguration") is not None:
        import capo_athena.types.engine_configuration

        out["engine_configuration"] = (
            capo_athena.types.engine_configuration._deserialize_json(
                data["EngineConfiguration"]
            )
        )
    if data.get("NotebookVersion") is not None:
        out["notebook_version"] = data["NotebookVersion"]
    if data.get("MonitoringConfiguration") is not None:
        import capo_athena.types.monitoring_configuration

        out["monitoring_configuration"] = (
            capo_athena.types.monitoring_configuration._deserialize_json(
                data["MonitoringConfiguration"]
            )
        )
    if data.get("SessionConfiguration") is not None:
        import capo_athena.types.session_configuration

        out["session_configuration"] = (
            capo_athena.types.session_configuration._deserialize_json(
                data["SessionConfiguration"]
            )
        )
    if data.get("Status") is not None:
        import capo_athena.types.session_status

        out["status"] = capo_athena.types.session_status._deserialize_json(
            data["Status"]
        )
    if data.get("Statistics") is not None:
        import capo_athena.types.session_statistics

        out["statistics"] = capo_athena.types.session_statistics._deserialize_json(
            data["Statistics"]
        )
    return out
