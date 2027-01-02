"""Generated from Smithy shape ``com.amazonaws.evs#ConnectorsChecksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.connector_check

ConnectorsChecksList: TypeAlias = list["capo_evs.types.connector_check.ConnectorCheck"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectorsChecksList:
    import capo_evs.types.connector_check

    out: ConnectorsChecksList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.connector_check._deserialize_aws_json_1_0(item))
    return out
