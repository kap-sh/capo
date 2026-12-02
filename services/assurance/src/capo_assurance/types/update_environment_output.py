"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateEnvironmentOutput``."""

from typing_extensions import TypedDict


class UpdateEnvironmentOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateEnvironmentOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateEnvironmentOutput:
    out: UpdateEnvironmentOutput = {}  # type: ignore[typeddict-item]
    return out
