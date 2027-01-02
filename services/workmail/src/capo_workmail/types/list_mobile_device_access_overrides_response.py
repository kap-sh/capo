"""Generated from Smithy shape ``com.amazonaws.workmail#ListMobileDeviceAccessOverridesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_overrides_list
    import capo_workmail.types.next_token


class ListMobileDeviceAccessOverridesResponse(TypedDict, closed=True):
    overrides: NotRequired[
        "capo_workmail.types.mobile_device_access_overrides_list.MobileDeviceAccessOverridesList"
    ]
    """<p>The list of mobile device access overrides that exist for the specified WorkMail organization and user.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. The value is “null” when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMobileDeviceAccessOverridesResponse:
    out: ListMobileDeviceAccessOverridesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Overrides") is not None:
        import capo_workmail.types.mobile_device_access_overrides_list

        out["overrides"] = (
            capo_workmail.types.mobile_device_access_overrides_list._deserialize_aws_json_1_1(
                data["Overrides"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
