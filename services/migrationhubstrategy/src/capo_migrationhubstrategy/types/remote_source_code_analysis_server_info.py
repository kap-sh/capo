"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#RemoteSourceCodeAnalysisServerInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string


class RemoteSourceCodeAnalysisServerInfo(TypedDict, closed=True):
    remote_source_code_analysis_server_configuration_timestamp: NotRequired[
        "capo_migrationhubstrategy.types.string.String"
    ]
    """<p>The time when the remote source code server was configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoteSourceCodeAnalysisServerInfo:
    out: RemoteSourceCodeAnalysisServerInfo = {}  # type: ignore[typeddict-item]
    if data.get("remoteSourceCodeAnalysisServerConfigurationTimestamp") is not None:
        out["remote_source_code_analysis_server_configuration_timestamp"] = data[
            "remoteSourceCodeAnalysisServerConfigurationTimestamp"
        ]
    return out
