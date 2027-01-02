"""Generated from Smithy shape ``com.amazonaws.codepipeline#UpdateActionTypeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_type_declaration


class UpdateActionTypeInput(TypedDict, closed=True):
    action_type: "capo_codepipeline.types.action_type_declaration.ActionTypeDeclaration"
    """<p>The action type definition for the action type to be updated.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateActionTypeInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.action_type_declaration

    out["actionType"] = (
        capo_codepipeline.types.action_type_declaration._serialize_aws_json_1_1(
            value["action_type"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateActionTypeInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.action_type_declaration

    out["actionType"] = capo_codepipeline.types.action_type_declaration._serialize_cbor(
        value["action_type"]
    )
    return out
