"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateAccessProfileOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.access_profile


class UpdateAccessProfileOutput(TypedDict, closed=True):
    access_profile: "capo_cloudwatchomni.types.access_profile.AccessProfile"
    """The access profile."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateAccessProfileOutput:
    out: UpdateAccessProfileOutput = {}  # type: ignore[typeddict-item]
    if data.get("accessProfile") is not None:
        import capo_cloudwatchomni.types.access_profile

        out["access_profile"] = (
            capo_cloudwatchomni.types.access_profile._deserialize_cbor(
                data["accessProfile"]
            )
        )
    else:
        raise DeserializationError("UpdateAccessProfileOutput.access_profile required")
    return out
