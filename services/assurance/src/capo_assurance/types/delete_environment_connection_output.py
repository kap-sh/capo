"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEnvironmentConnectionOutput``."""

from typing_extensions import TypedDict


class DeleteEnvironmentConnectionOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteEnvironmentConnectionOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteEnvironmentConnectionOutput:
    out: DeleteEnvironmentConnectionOutput = {}  # type: ignore[typeddict-item]
    return out
