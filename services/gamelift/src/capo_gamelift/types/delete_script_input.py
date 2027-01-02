"""Generated from Smithy shape ``com.amazonaws.gamelift#DeleteScriptInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.script_id_or_arn


class DeleteScriptInput(TypedDict, closed=True):
    script_id: NotRequired["capo_gamelift.types.script_id_or_arn.ScriptIdOrArn"]
    """<p>A unique identifier for the Realtime script to delete. You can use either the script ID or ARN value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteScriptInput) -> dict:
    out: dict = {}
    if "script_id" in value:
        out["ScriptId"] = value["script_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteScriptInput) -> dict:
    out: dict = {}
    if "script_id" in value:
        out["ScriptId"] = value["script_id"]
    return out
