"""Generated from Smithy shape ``com.amazonaws.iot#Destination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.s3_destination


class Destination(TypedDict, closed=True):
    s3_destination: NotRequired["capo_iot.types.s3_destination.S3Destination"]
    """<p>Describes the location in S3 of the updated firmware.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Destination) -> dict:
    out: dict = {}
    if "s3_destination" in value:
        import capo_iot.types.s3_destination

        out["s3Destination"] = capo_iot.types.s3_destination._serialize_json(
            value["s3_destination"]
        )
    return out


def _deserialize_json(data: dict) -> Destination:
    out: Destination = {}  # type: ignore[typeddict-item]
    if data.get("s3Destination") is not None:
        import capo_iot.types.s3_destination

        out["s3_destination"] = capo_iot.types.s3_destination._deserialize_json(
            data["s3Destination"]
        )
    return out
