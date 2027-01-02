"""Generated from Smithy shape ``com.amazonaws.codebuild#UpdateFleetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.fleet


class UpdateFleetOutput(TypedDict, closed=True):
    fleet: NotRequired["capo_codebuild.types.fleet.Fleet"]
    """<p>A <code>Fleet</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateFleetOutput:
    out: UpdateFleetOutput = {}  # type: ignore[typeddict-item]
    if data.get("fleet") is not None:
        import capo_codebuild.types.fleet

        out["fleet"] = capo_codebuild.types.fleet._deserialize_aws_json_1_1(
            data["fleet"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateFleetOutput:
    out: UpdateFleetOutput = {}  # type: ignore[typeddict-item]
    if data.get("fleet") is not None:
        import capo_codebuild.types.fleet

        out["fleet"] = capo_codebuild.types.fleet._deserialize_cbor(data["fleet"])
    return out
