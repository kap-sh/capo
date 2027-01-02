"""Generated from Smithy shape ``com.amazonaws.transfer#ConnectorFileTransferResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.connector_file_transfer_result

ConnectorFileTransferResults: TypeAlias = list[
    "capo_transfer.types.connector_file_transfer_result.ConnectorFileTransferResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectorFileTransferResults:
    import capo_transfer.types.connector_file_transfer_result

    out: ConnectorFileTransferResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transfer.types.connector_file_transfer_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
