"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Profile``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.credit_pool_list
    import capo_kiro_admin.types.identity_details
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.profile_description
    import capo_kiro_admin.types.profile_name
    import capo_kiro_admin.types.profile_status


class Profile(TypedDict, closed=True):
    arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of the profile."""
    identity_details: NotRequired[
        "capo_kiro_admin.types.identity_details.IdentityDetails"
    ]
    """The identity source that the profile's users and groups come from."""
    profile_name: "capo_kiro_admin.types.profile_name.ProfileName"
    """The name of the profile."""
    description: NotRequired[
        "capo_kiro_admin.types.profile_description.ProfileDescription"
    ]
    """The description of the profile."""
    status: NotRequired["capo_kiro_admin.types.profile_status.ProfileStatus"]
    """The status of the profile."""
    credit_pools: NotRequired["capo_kiro_admin.types.credit_pool_list.CreditPoolList"]
    """The profile's credit pool. Absent until the credit pool is created."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Profile:
    out: Profile = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("identityDetails") is not None:
        import capo_kiro_admin.types.identity_details

        out["identity_details"] = (
            capo_kiro_admin.types.identity_details._deserialize_aws_json_1_0(
                data["identityDetails"]
            )
        )
    if data.get("profileName") is not None:
        out["profile_name"] = data["profileName"]
    else:
        out["profile_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_kiro_admin.types.profile_status

        out["status"] = capo_kiro_admin.types.profile_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("creditPools") is not None:
        import capo_kiro_admin.types.credit_pool_list

        out["credit_pools"] = (
            capo_kiro_admin.types.credit_pool_list._deserialize_aws_json_1_0(
                data["creditPools"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Profile:
    out: Profile = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("identityDetails") is not None:
        import capo_kiro_admin.types.identity_details

        out["identity_details"] = (
            capo_kiro_admin.types.identity_details._deserialize_cbor(
                data["identityDetails"]
            )
        )
    if data.get("profileName") is not None:
        out["profile_name"] = data["profileName"]
    else:
        out["profile_name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_kiro_admin.types.profile_status

        out["status"] = capo_kiro_admin.types.profile_status._deserialize_cbor(
            data["status"]
        )
    if data.get("creditPools") is not None:
        import capo_kiro_admin.types.credit_pool_list

        out["credit_pools"] = capo_kiro_admin.types.credit_pool_list._deserialize_cbor(
            data["creditPools"]
        )
    return out


def _redact_sensitive(value: Profile) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "identity_details" in value:
        import capo_kiro_admin.types.identity_details

        out["identity_details"] = (
            capo_kiro_admin.types.identity_details._redact_sensitive(
                value["identity_details"]
            )
        )
    return out
