"""Generated from Smithy shape ``com.amazonaws.transfer#SftpConnectorTrustedHostKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.sftp_connector_trusted_host_key

SftpConnectorTrustedHostKeyList: TypeAlias = list[
    "capo_transfer.types.sftp_connector_trusted_host_key.SftpConnectorTrustedHostKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SftpConnectorTrustedHostKeyList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SftpConnectorTrustedHostKeyList:
    return [item for item in data if item is not None]
