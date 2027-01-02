"""Generated from Smithy shape ``com.amazonaws.eventbridge#EndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eventbridge.types.endpoint

EndpointList: TypeAlias = list["capo_eventbridge.types.endpoint.Endpoint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointList:
    import capo_eventbridge.types.endpoint

    out: EndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eventbridge.types.endpoint._deserialize_aws_json_1_1(item))
    return out
