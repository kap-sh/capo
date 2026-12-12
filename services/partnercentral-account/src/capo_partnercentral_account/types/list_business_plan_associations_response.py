"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_summary_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanAssociationsResponse(TypedDict, closed=True):
    associations: "capo_partnercentral_account.types.association_summary_list.AssociationSummaryList"
    """<p>The associations on this page. A page can be empty while more results remain.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanAssociationsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.association_summary_list

    out["Associations"] = (
        capo_partnercentral_account.types.association_summary_list.serialize_aws_json_1_0(
            value["associations"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanAssociationsResponse:
    out: ListBusinessPlanAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_partnercentral_account.types.association_summary_list

        out["associations"] = (
            capo_partnercentral_account.types.association_summary_list.deserialize_aws_json_1_0(
                data["Associations"]
            )
        )
    else:
        out["associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
