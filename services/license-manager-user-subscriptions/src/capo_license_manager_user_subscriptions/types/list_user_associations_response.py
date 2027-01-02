"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ListUserAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.instance_user_summary_list


class ListUserAssociationsResponse(TypedDict, closed=True):
    instance_user_summaries: NotRequired[
        "capo_license_manager_user_subscriptions.types.instance_user_summary_list.InstanceUserSummaryList"
    ]
    """<p>Metadata that describes the list user association operation.</p>"""
    next_token: NotRequired["str"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUserAssociationsResponse:
    out: ListUserAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InstanceUserSummaries") is not None:
        import capo_license_manager_user_subscriptions.types.instance_user_summary_list

        out["instance_user_summaries"] = (
            capo_license_manager_user_subscriptions.types.instance_user_summary_list._deserialize_json(
                data["InstanceUserSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
