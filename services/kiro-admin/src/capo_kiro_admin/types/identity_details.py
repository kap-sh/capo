"""Generated from Smithy shape ``com.amazonaws.kiroadmin#IdentityDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_kiro_admin.errors import DeserializationError
from capo_kiro_admin.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_identity_details
    import capo_kiro_admin.types.sso_identity_details


class IdentityDetailsSsoIdentityDetailsMember(TypedDict, closed=True):
    ssoIdentityDetails: "capo_kiro_admin.types.sso_identity_details.SSOIdentityDetails"


class IdentityDetailsExternalIdentityDetailsMember(TypedDict, closed=True):
    externalIdentityDetails: (
        "capo_kiro_admin.types.external_identity_details.ExternalIdentityDetails"
    )


IdentityDetails: TypeAlias = (
    IdentityDetailsSsoIdentityDetailsMember
    | IdentityDetailsExternalIdentityDetailsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IdentityDetails:
    if data.get("ssoIdentityDetails") is not None:
        import capo_kiro_admin.types.sso_identity_details

        return {
            "ssoIdentityDetails": capo_kiro_admin.types.sso_identity_details._deserialize_aws_json_1_0(
                data["ssoIdentityDetails"]
            )
        }
    elif data.get("externalIdentityDetails") is not None:
        import capo_kiro_admin.types.external_identity_details

        return {
            "externalIdentityDetails": capo_kiro_admin.types.external_identity_details._deserialize_aws_json_1_0(
                data["externalIdentityDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IdentityDetails: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> IdentityDetails:
    if data.get("ssoIdentityDetails") is not None:
        import capo_kiro_admin.types.sso_identity_details

        return {
            "ssoIdentityDetails": capo_kiro_admin.types.sso_identity_details._deserialize_cbor(
                data["ssoIdentityDetails"]
            )
        }
    elif data.get("externalIdentityDetails") is not None:
        import capo_kiro_admin.types.external_identity_details

        return {
            "externalIdentityDetails": capo_kiro_admin.types.external_identity_details._deserialize_cbor(
                data["externalIdentityDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IdentityDetails: no recognized variant key")


def _redact_sensitive(value: IdentityDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "externalIdentityDetails" in value:
        import capo_kiro_admin.types.external_identity_details

        out["externalIdentityDetails"] = (
            capo_kiro_admin.types.external_identity_details._redact_sensitive(
                value["externalIdentityDetails"]
            )
        )
    return out
