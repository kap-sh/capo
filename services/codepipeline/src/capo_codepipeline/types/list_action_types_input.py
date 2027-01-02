"""Generated from Smithy shape ``com.amazonaws.codepipeline#ListActionTypesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.action_owner
    import capo_codepipeline.types.aws_region_name
    import capo_codepipeline.types.next_token


class ListActionTypesInput(TypedDict, closed=True):
    action_owner_filter: NotRequired["capo_codepipeline.types.action_owner.ActionOwner"]
    """<p>Filters the list of action types to those created by a specified entity.</p>"""
    next_token: NotRequired["capo_codepipeline.types.next_token.NextToken"]
    """<p>An identifier that was returned from the previous list action types call, which can be used to return the next set of action types in the list.</p>"""
    region_filter: NotRequired["capo_codepipeline.types.aws_region_name.AWSRegionName"]
    """<p>The Region to filter on for the list of action types.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListActionTypesInput) -> dict:
    out: dict = {}
    if "action_owner_filter" in value:
        import capo_codepipeline.types.action_owner

        out["actionOwnerFilter"] = (
            capo_codepipeline.types.action_owner._serialize_aws_json_1_1(
                value["action_owner_filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "region_filter" in value:
        out["regionFilter"] = value["region_filter"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListActionTypesInput) -> dict:
    out: dict = {}
    if "action_owner_filter" in value:
        import capo_codepipeline.types.action_owner

        out["actionOwnerFilter"] = capo_codepipeline.types.action_owner._serialize_cbor(
            value["action_owner_filter"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "region_filter" in value:
        out["regionFilter"] = value["region_filter"]
    return out
