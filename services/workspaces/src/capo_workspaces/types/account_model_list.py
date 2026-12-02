"""Generated from Smithy shape ``com.amazonaws.workspaces#AccountModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.account_model

AccountModelList: TypeAlias = list["capo_workspaces.types.account_model.AccountModel"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AccountModelList) -> list:
    import capo_workspaces.types.account_model

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.account_model.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> AccountModelList:
    import capo_workspaces.types.account_model

    out: AccountModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.account_model.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AccountModelList) -> list:
    import capo_workspaces.types.account_model

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.account_model.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AccountModelList:
    import capo_workspaces.types.account_model

    out: AccountModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.account_model.deserialize_cbor(item))
    return out
