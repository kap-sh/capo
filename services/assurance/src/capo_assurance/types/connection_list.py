"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.environment_connection_summary

ConnectionList: TypeAlias = list[
    "capo_assurance.types.environment_connection_summary.EnvironmentConnectionSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConnectionList:
    import capo_assurance.types.environment_connection_summary

    out: ConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.environment_connection_summary._deserialize_cbor(item)
        )
    return out
