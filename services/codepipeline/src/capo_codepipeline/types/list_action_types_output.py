"""Generated from Smithy shape ``com.amazonaws.codepipeline#ListActionTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_type_list
    import capo_codepipeline.types.next_token


class ListActionTypesOutput(TypedDict, closed=True):
    action_types: "capo_codepipeline.types.action_type_list.ActionTypeList"
    """<p>Provides details of the action types.</p>"""
    next_token: NotRequired["capo_codepipeline.types.next_token.NextToken"]
    """<p>If the amount of returned information is significantly large, an identifier is also returned. It can be used in a subsequent list action types call to return the next set of action types in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListActionTypesOutput:
    out: ListActionTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("actionTypes") is not None:
        import capo_codepipeline.types.action_type_list

        out["action_types"] = (
            capo_codepipeline.types.action_type_list._deserialize_aws_json_1_1(
                data["actionTypes"]
            )
        )
    else:
        out["action_types"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListActionTypesOutput:
    out: ListActionTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("actionTypes") is not None:
        import capo_codepipeline.types.action_type_list

        out["action_types"] = (
            capo_codepipeline.types.action_type_list._deserialize_cbor(
                data["actionTypes"]
            )
        )
    else:
        out["action_types"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
