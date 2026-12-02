"""Generated from Smithy shape ``com.amazonaws.assurance#GetFrameworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.framework


class GetFrameworkOutput(TypedDict, closed=True):
    framework: "capo_assurance.types.framework.Framework"
    """<p>The name of the compliance framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetFrameworkOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.framework

    out["framework"] = capo_assurance.types.framework.serialize_cbor(value["framework"])
    return out


def deserialize_cbor(data: dict) -> GetFrameworkOutput:
    out: GetFrameworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("framework") is not None:
        import capo_assurance.types.framework

        out["framework"] = capo_assurance.types.framework.deserialize_cbor(
            data["framework"]
        )
    else:
        raise DeserializationError("GetFrameworkOutput.framework required")
    return out
