"""Generated from Smithy shape ``com.amazonaws.workspaces#ListAccountModelsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.account_model_list
    import capo_workspaces.types.pagination_token


class ListAccountModelsResult(TypedDict, closed=True):
    models: "capo_workspaces.types.account_model_list.AccountModelList"
    """<p>The models.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results, or null if there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListAccountModelsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.account_model_list

    out["Models"] = capo_workspaces.types.account_model_list.serialize_aws_json_1_1(
        value["models"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListAccountModelsResult:
    out: ListAccountModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.account_model_list

        out["models"] = (
            capo_workspaces.types.account_model_list.deserialize_aws_json_1_1(
                data["Models"]
            )
        )
    else:
        out["models"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAccountModelsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.account_model_list

    out["Models"] = capo_workspaces.types.account_model_list.serialize_cbor(
        value["models"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAccountModelsResult:
    out: ListAccountModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.account_model_list

        out["models"] = capo_workspaces.types.account_model_list.deserialize_cbor(
            data["Models"]
        )
    else:
        out["models"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
