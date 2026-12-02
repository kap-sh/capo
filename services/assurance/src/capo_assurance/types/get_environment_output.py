"""Generated from Smithy shape ``com.amazonaws.assurance#GetEnvironmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.environment


class GetEnvironmentOutput(TypedDict, closed=True):
    environment: "capo_assurance.types.environment.Environment"
    """<p>The governance environment that was retrieved.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetEnvironmentOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.environment

    out["environment"] = capo_assurance.types.environment.serialize_cbor(
        value["environment"]
    )
    return out


def deserialize_cbor(data: dict) -> GetEnvironmentOutput:
    out: GetEnvironmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_assurance.types.environment

        out["environment"] = capo_assurance.types.environment.deserialize_cbor(
            data["environment"]
        )
    else:
        raise DeserializationError("GetEnvironmentOutput.environment required")
    return out
