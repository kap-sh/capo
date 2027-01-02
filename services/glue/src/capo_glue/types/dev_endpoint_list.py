"""Generated from Smithy shape ``com.amazonaws.glue#DevEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.dev_endpoint

DevEndpointList: TypeAlias = list["capo_glue.types.dev_endpoint.DevEndpoint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DevEndpointList:
    import capo_glue.types.dev_endpoint

    out: DevEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.dev_endpoint._deserialize_aws_json_1_1(item))
    return out
