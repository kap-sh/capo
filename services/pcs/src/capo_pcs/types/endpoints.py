"""Generated from Smithy shape ``com.amazonaws.pcs#Endpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.endpoint

Endpoints: TypeAlias = list["capo_pcs.types.endpoint.Endpoint"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Endpoints:
    import capo_pcs.types.endpoint

    out: Endpoints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.endpoint._deserialize_aws_json_1_0(item))
    return out
