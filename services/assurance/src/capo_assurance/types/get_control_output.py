"""Generated from Smithy shape ``com.amazonaws.assurance#GetControlOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.control


class GetControlOutput(TypedDict, closed=True):
    control: "capo_assurance.types.control.Control"
    """<p>The control.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetControlOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.control

    out["control"] = capo_assurance.types.control.serialize_cbor(value["control"])
    return out


def deserialize_cbor(data: dict) -> GetControlOutput:
    out: GetControlOutput = {}  # type: ignore[typeddict-item]
    if data.get("control") is not None:
        import capo_assurance.types.control

        out["control"] = capo_assurance.types.control.deserialize_cbor(data["control"])
    else:
        raise DeserializationError("GetControlOutput.control required")
    return out
