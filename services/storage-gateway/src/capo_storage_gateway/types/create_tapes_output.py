"""Generated from Smithy shape ``com.amazonaws.storagegateway#CreateTapesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape_ar_ns


class CreateTapesOutput(TypedDict, closed=True):
    tape_ar_ns: NotRequired["capo_storage_gateway.types.tape_ar_ns.TapeARNs"]
    """<p>A list of unique Amazon Resource Names (ARNs) that represents the virtual tapes that were created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTapesOutput:
    out: CreateTapesOutput = {}  # type: ignore[typeddict-item]
    if data.get("TapeARNs") is not None:
        import capo_storage_gateway.types.tape_ar_ns

        out["tape_ar_ns"] = (
            capo_storage_gateway.types.tape_ar_ns._deserialize_aws_json_1_1(
                data["TapeARNs"]
            )
        )
    return out
