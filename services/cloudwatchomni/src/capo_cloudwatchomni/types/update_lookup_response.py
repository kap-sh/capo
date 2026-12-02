"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateLookupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.arn


class UpdateLookupResponse(TypedDict, closed=True):
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of the lookup table."""
    updated_at: "datetime.datetime"
    """The timestamp when the lookup table's content was last written."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateLookupResponse) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> UpdateLookupResponse:
    out: UpdateLookupResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
