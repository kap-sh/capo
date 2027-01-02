"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#ListLinuxSubscriptionInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.instance_list


class ListLinuxSubscriptionInstancesResponse(TypedDict, closed=True):
    instances: NotRequired[
        "capo_license_manager_linux_subscriptions.types.instance_list.InstanceList"
    ]
    """<p>An array that contains instance objects.</p>"""
    next_token: NotRequired["str"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLinuxSubscriptionInstancesResponse:
    out: ListLinuxSubscriptionInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Instances") is not None:
        import capo_license_manager_linux_subscriptions.types.instance_list

        out["instances"] = (
            capo_license_manager_linux_subscriptions.types.instance_list._deserialize_json(
                data["Instances"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
