"""Generated from Smithy shape ``com.amazonaws.interconnect#GetEnvironmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_interconnect.types.environment


class GetEnvironmentResponse(TypedDict, closed=True):
    environment: "capo_interconnect.types.environment.Environment"
    """<p>The requested <a>Environment</a> structure.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetEnvironmentResponse:
    out: GetEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_interconnect.types.environment

        out["environment"] = (
            capo_interconnect.types.environment._deserialize_aws_json_1_0(
                data["environment"]
            )
        )
    else:
        raise DeserializationError("GetEnvironmentResponse.environment required")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetEnvironmentResponse:
    out: GetEnvironmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        import capo_interconnect.types.environment

        out["environment"] = capo_interconnect.types.environment._deserialize_cbor(
            data["environment"]
        )
    else:
        raise DeserializationError("GetEnvironmentResponse.environment required")
    return out
