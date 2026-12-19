"""Generated from Smithy shape ``com.amazonaws.coda#GetCapabilityOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.capability_detail


class GetCapabilityOutput(TypedDict, closed=True):
    capability: "capo_coda.types.capability_detail.CapabilityDetail"
    """<p>The capability.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCapabilityOutput) -> dict:
    out: dict = {}
    import capo_coda.types.capability_detail

    out["Capability"] = capo_coda.types.capability_detail.serialize_aws_json_1_0(
        value["capability"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCapabilityOutput:
    out: GetCapabilityOutput = {}  # type: ignore[typeddict-item]
    if data.get("Capability") is not None:
        import capo_coda.types.capability_detail

        out["capability"] = capo_coda.types.capability_detail.deserialize_aws_json_1_0(
            data["Capability"]
        )
    else:
        raise DeserializationError("GetCapabilityOutput.capability required")
    return out
