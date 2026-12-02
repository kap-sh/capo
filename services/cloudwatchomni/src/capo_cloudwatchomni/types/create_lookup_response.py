"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateLookupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.arn


class CreateLookupResponse(TypedDict, closed=True):
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of the lookup table."""
    created_at: "datetime.datetime"
    """The timestamp when the lookup table was created."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateLookupResponse) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    return out


def deserialize_cbor(data: dict) -> CreateLookupResponse:
    out: CreateLookupResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
