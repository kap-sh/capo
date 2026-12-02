"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.environment_connection_summary

ConnectionList: TypeAlias = list[
    "capo_assurance.types.environment_connection_summary.EnvironmentConnectionSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionList) -> list:
    import capo_assurance.types.environment_connection_summary

    out: list = []
    for item in value:
        out.append(
            capo_assurance.types.environment_connection_summary.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> ConnectionList:
    import capo_assurance.types.environment_connection_summary

    out: ConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_assurance.types.environment_connection_summary.deserialize_cbor(item)
        )
    return out
