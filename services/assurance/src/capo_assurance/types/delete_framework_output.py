"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteFrameworkOutput``."""

from typing_extensions import TypedDict


class DeleteFrameworkOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteFrameworkOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteFrameworkOutput:
    out: DeleteFrameworkOutput = {}  # type: ignore[typeddict-item]
    return out
