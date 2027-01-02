"""Generated from Smithy shape ``com.amazonaws.workspaces#ModelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_summary

ModelSummaryList: TypeAlias = list["capo_workspaces.types.model_summary.ModelSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelSummaryList:
    import capo_workspaces.types.model_summary

    out: ModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ModelSummaryList:
    import capo_workspaces.types.model_summary

    out: ModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.model_summary._deserialize_cbor(item))
    return out
