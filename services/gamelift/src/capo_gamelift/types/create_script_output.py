"""Generated from Smithy shape ``com.amazonaws.gamelift#CreateScriptOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.script


class CreateScriptOutput(TypedDict, closed=True):
    script: NotRequired["capo_gamelift.types.script.Script"]
    """<p>The newly created script record with a unique script ID and ARN. The new script's storage location reflects an Amazon S3 location: (1) If the script was uploaded from an S3 bucket under your account, the storage location reflects the information that was provided in the <i>CreateScript</i> request; (2) If the script file was uploaded from a local zip file, the storage location reflects an S3 location controlled by the Amazon GameLift Servers service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateScriptOutput:
    out: CreateScriptOutput = {}  # type: ignore[typeddict-item]
    if data.get("Script") is not None:
        import capo_gamelift.types.script

        out["script"] = capo_gamelift.types.script._deserialize_aws_json_1_1(
            data["Script"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateScriptOutput:
    out: CreateScriptOutput = {}  # type: ignore[typeddict-item]
    if data.get("Script") is not None:
        import capo_gamelift.types.script

        out["script"] = capo_gamelift.types.script._deserialize_cbor(data["Script"])
    return out
