"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListInstanceProfilesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.instance_profiles
    import capo_device_farm.types.pagination_token


class ListInstanceProfilesResult(TypedDict, closed=True):
    instance_profiles: NotRequired[
        "capo_device_farm.types.instance_profiles.InstanceProfiles"
    ]
    """<p>An object that contains information about your instance profiles.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that can be used in the next call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInstanceProfilesResult:
    out: ListInstanceProfilesResult = {}  # type: ignore[typeddict-item]
    if data.get("instanceProfiles") is not None:
        import capo_device_farm.types.instance_profiles

        out["instance_profiles"] = (
            capo_device_farm.types.instance_profiles._deserialize_aws_json_1_1(
                data["instanceProfiles"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
