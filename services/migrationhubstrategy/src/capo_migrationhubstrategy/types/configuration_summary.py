"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.ip_address_based_remote_info_list
    import capo_migrationhubstrategy.types.pipeline_info_list
    import capo_migrationhubstrategy.types.remote_source_code_analysis_server_info
    import capo_migrationhubstrategy.types.vcenter_based_remote_info_list
    import capo_migrationhubstrategy.types.version_control_info_list


class ConfigurationSummary(TypedDict, closed=True):
    vcenter_based_remote_info_list: NotRequired[
        "capo_migrationhubstrategy.types.vcenter_based_remote_info_list.VcenterBasedRemoteInfoList"
    ]
    """<p>The list of vCenter configurations.</p>"""
    ip_address_based_remote_info_list: NotRequired[
        "capo_migrationhubstrategy.types.ip_address_based_remote_info_list.IPAddressBasedRemoteInfoList"
    ]
    """<p>IP address based configurations.</p>"""
    version_control_info_list: NotRequired[
        "capo_migrationhubstrategy.types.version_control_info_list.VersionControlInfoList"
    ]
    """<p>The list of the version control configurations.</p>"""
    pipeline_info_list: NotRequired[
        "capo_migrationhubstrategy.types.pipeline_info_list.PipelineInfoList"
    ]
    """<p>The list of pipeline info configurations.</p>"""
    remote_source_code_analysis_server_info: NotRequired[
        "capo_migrationhubstrategy.types.remote_source_code_analysis_server_info.RemoteSourceCodeAnalysisServerInfo"
    ]
    """<p>Info about the remote server source code configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationSummary:
    out: ConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("vcenterBasedRemoteInfoList") is not None:
        import capo_migrationhubstrategy.types.vcenter_based_remote_info_list

        out["vcenter_based_remote_info_list"] = (
            capo_migrationhubstrategy.types.vcenter_based_remote_info_list._deserialize_json(
                data["vcenterBasedRemoteInfoList"]
            )
        )
    if data.get("ipAddressBasedRemoteInfoList") is not None:
        import capo_migrationhubstrategy.types.ip_address_based_remote_info_list

        out["ip_address_based_remote_info_list"] = (
            capo_migrationhubstrategy.types.ip_address_based_remote_info_list._deserialize_json(
                data["ipAddressBasedRemoteInfoList"]
            )
        )
    if data.get("versionControlInfoList") is not None:
        import capo_migrationhubstrategy.types.version_control_info_list

        out["version_control_info_list"] = (
            capo_migrationhubstrategy.types.version_control_info_list._deserialize_json(
                data["versionControlInfoList"]
            )
        )
    if data.get("pipelineInfoList") is not None:
        import capo_migrationhubstrategy.types.pipeline_info_list

        out["pipeline_info_list"] = (
            capo_migrationhubstrategy.types.pipeline_info_list._deserialize_json(
                data["pipelineInfoList"]
            )
        )
    if data.get("remoteSourceCodeAnalysisServerInfo") is not None:
        import capo_migrationhubstrategy.types.remote_source_code_analysis_server_info

        out["remote_source_code_analysis_server_info"] = (
            capo_migrationhubstrategy.types.remote_source_code_analysis_server_info._deserialize_json(
                data["remoteSourceCodeAnalysisServerInfo"]
            )
        )
    return out
