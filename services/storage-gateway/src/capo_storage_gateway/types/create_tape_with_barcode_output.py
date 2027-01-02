"""Generated from Smithy shape ``com.amazonaws.storagegateway#CreateTapeWithBarcodeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_arn


class CreateTapeWithBarcodeOutput(TypedDict, closed=True):
    tape_arn: NotRequired["capo_storage_gateway.types.tape_arn.TapeARN"]
    """<p>A unique Amazon Resource Name (ARN) that represents the virtual tape that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTapeWithBarcodeOutput:
    out: CreateTapeWithBarcodeOutput = {}  # type: ignore[typeddict-item]
    if data.get("TapeARN") is not None:
        out["tape_arn"] = data["TapeARN"]
    return out
