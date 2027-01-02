"""Generated from Smithy shape ``com.amazonaws.workspaces#AccountModel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.account_model_status
    import capo_workspaces.types.model_id
    import capo_workspaces.types.model_name


class AccountModel(TypedDict, closed=True):
    model_id: "capo_workspaces.types.model_id.ModelId"
    """<p>The identifier of the model.</p>"""
    name: NotRequired["capo_workspaces.types.model_name.ModelName"]
    """<p>The name of the model. This field is absent when the model is no longer in the supported model catalog.</p>"""
    status: "capo_workspaces.types.account_model_status.AccountModelStatus"
    """<p>The status of the model on your account's model list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AccountModel:
    out: AccountModel = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_workspaces.types.account_model_status

        out["status"] = (
            capo_workspaces.types.account_model_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.account_model_status.AccountModelStatus", ""
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AccountModel:
    out: AccountModel = {}  # type: ignore[typeddict-item]
    if data.get("ModelId") is not None:
        out["model_id"] = data["ModelId"]
    else:
        out["model_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_workspaces.types.account_model_status

        out["status"] = capo_workspaces.types.account_model_status._deserialize_cbor(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.account_model_status.AccountModelStatus", ""
        )
    return out
