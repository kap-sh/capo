"""Generated from Smithy shape ``com.amazonaws.transfer#SftpConnectorConnectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.sftp_connector_host_key


class SftpConnectorConnectionDetails(TypedDict, closed=True):
    host_key: NotRequired[
        "capo_transfer.types.sftp_connector_host_key.SftpConnectorHostKey"
    ]
    """<p>The SSH public key of the remote SFTP server. This is returned during the initial connection attempt when you call <code>TestConnection</code>. It allows you to retrieve the valid server host key to update the connector when you are unable to obtain it in advance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SftpConnectorConnectionDetails:
    out: SftpConnectorConnectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("HostKey") is not None:
        out["host_key"] = data["HostKey"]
    return out
