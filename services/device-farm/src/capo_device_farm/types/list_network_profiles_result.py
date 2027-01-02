"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListNetworkProfilesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.network_profiles
    import capo_device_farm.types.pagination_token


class ListNetworkProfilesResult(TypedDict, closed=True):
    network_profiles: NotRequired[
        "capo_device_farm.types.network_profiles.NetworkProfiles"
    ]
    """<p>A list of the available network profiles.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListNetworkProfilesResult:
    out: ListNetworkProfilesResult = {}  # type: ignore[typeddict-item]
    if data.get("networkProfiles") is not None:
        import capo_device_farm.types.network_profiles

        out["network_profiles"] = (
            capo_device_farm.types.network_profiles._deserialize_aws_json_1_1(
                data["networkProfiles"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
