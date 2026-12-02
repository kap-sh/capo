"""Generated from Smithy shape ``com.amazonaws.assurance#GetControlGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.control_group


class GetControlGroupOutput(TypedDict, closed=True):
    control_group: "capo_assurance.types.control_group.ControlGroup"
    """<p>The control group.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetControlGroupOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.control_group

    out["controlGroup"] = capo_assurance.types.control_group.serialize_cbor(
        value["control_group"]
    )
    return out


def deserialize_cbor(data: dict) -> GetControlGroupOutput:
    out: GetControlGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("controlGroup") is not None:
        import capo_assurance.types.control_group

        out["control_group"] = capo_assurance.types.control_group.deserialize_cbor(
            data["controlGroup"]
        )
    else:
        raise DeserializationError("GetControlGroupOutput.control_group required")
    return out
