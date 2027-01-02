"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AccessProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.access_profile_type
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.assume_status
    import capo_cloudwatchomni.types.profile_id
    import capo_cloudwatchomni.types.space_id


class AccessProfile(TypedDict, closed=True):
    profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId"
    """The unique ID of the access profile."""
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The ID of the space the profile belongs to."""
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of this access profile."""
    name: "str"
    """A name that identifies the access profile."""
    description: NotRequired["str"]
    """An optional description of the access profile."""
    created_at: "datetime.datetime"
    """The timestamp when the access profile was created."""
    updated_at: "datetime.datetime"
    """The timestamp when the access profile was last updated."""
    assume_status: NotRequired["capo_cloudwatchomni.types.assume_status.AssumeStatus"]
    """The calling principal's authorization to assume this access profile."""
    profile_type: NotRequired[
        "capo_cloudwatchomni.types.access_profile_type.AccessProfileType"
    ]
    """Who manages the access profile."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AccessProfile:
    out: AccessProfile = {}  # type: ignore[typeddict-item]
    if data.get("profileId") is not None:
        out["profile_id"] = data["profileId"]
    else:
        out["profile_id"] = ""
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp._deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("assumeStatus") is not None:
        import capo_cloudwatchomni.types.assume_status

        out["assume_status"] = (
            capo_cloudwatchomni.types.assume_status._deserialize_cbor(
                data["assumeStatus"]
            )
        )
    if data.get("profileType") is not None:
        import capo_cloudwatchomni.types.access_profile_type

        out["profile_type"] = (
            capo_cloudwatchomni.types.access_profile_type._deserialize_cbor(
                data["profileType"]
            )
        )
    return out
