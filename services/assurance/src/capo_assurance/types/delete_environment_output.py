"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEnvironmentOutput``."""

from typing_extensions import TypedDict


class DeleteEnvironmentOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteEnvironmentOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteEnvironmentOutput:
    out: DeleteEnvironmentOutput = {}  # type: ignore[typeddict-item]
    return out
