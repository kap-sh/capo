"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateAccountModelsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.account_model_id_list


class DisassociateAccountModelsRequest(TypedDict, closed=True):
    model_ids: "capo_workspaces.types.account_model_id_list.AccountModelIdList"
    """<p>The identifiers of the models to remove from your account's model list.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateAccountModelsRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.account_model_id_list

    out["ModelIds"] = (
        capo_workspaces.types.account_model_id_list._serialize_aws_json_1_1(
            value["model_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateAccountModelsRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.account_model_id_list

    out["ModelIds"] = capo_workspaces.types.account_model_id_list._serialize_cbor(
        value["model_ids"]
    )
    return out
