"""Generated from Smithy shape ``com.amazonaws.workspaces#ListSupportedModelsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.model_summary_list
    import capo_workspaces.types.pagination_token


class ListSupportedModelsResult(TypedDict, closed=True):
    model_summaries: "capo_workspaces.types.model_summary_list.ModelSummaryList"
    """<p>The model summaries.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results, or null if there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListSupportedModelsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_summary_list

    out["ModelSummaries"] = (
        capo_workspaces.types.model_summary_list.serialize_aws_json_1_1(
            value["model_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListSupportedModelsResult:
    out: ListSupportedModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("ModelSummaries") is not None:
        import capo_workspaces.types.model_summary_list

        out["model_summaries"] = (
            capo_workspaces.types.model_summary_list.deserialize_aws_json_1_1(
                data["ModelSummaries"]
            )
        )
    else:
        out["model_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListSupportedModelsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.model_summary_list

    out["ModelSummaries"] = capo_workspaces.types.model_summary_list.serialize_cbor(
        value["model_summaries"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListSupportedModelsResult:
    out: ListSupportedModelsResult = {}  # type: ignore[typeddict-item]
    if data.get("ModelSummaries") is not None:
        import capo_workspaces.types.model_summary_list

        out["model_summaries"] = (
            capo_workspaces.types.model_summary_list.deserialize_cbor(
                data["ModelSummaries"]
            )
        )
    else:
        out["model_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
