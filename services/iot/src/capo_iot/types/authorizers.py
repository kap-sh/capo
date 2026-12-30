"""Generated from Smithy shape ``com.amazonaws.iot#Authorizers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.authorizer_summary

Authorizers: TypeAlias = list["capo_iot.types.authorizer_summary.AuthorizerSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Authorizers:
    import capo_iot.types.authorizer_summary

    out: Authorizers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.authorizer_summary.deserialize_json(item))
    return out
