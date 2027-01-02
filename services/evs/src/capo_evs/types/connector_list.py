"""Generated from Smithy shape ``com.amazonaws.evs#ConnectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.connector

ConnectorList: TypeAlias = list["capo_evs.types.connector.Connector"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConnectorList:
    import capo_evs.types.connector

    out: ConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.connector._deserialize_aws_json_1_0(item))
    return out
