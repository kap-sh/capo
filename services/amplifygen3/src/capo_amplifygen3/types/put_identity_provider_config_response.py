"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PutIdentityProviderConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.identity_provider_status


class PutIdentityProviderConfigResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.identity_provider_status.IdentityProviderStatus"
    """<p>The status of the identity provider configuration.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutIdentityProviderConfigResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.identity_provider_status

    out["Status"] = capo_amplifygen3.types.identity_provider_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> PutIdentityProviderConfigResponse:
    out: PutIdentityProviderConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.identity_provider_status

        out["status"] = (
            capo_amplifygen3.types.identity_provider_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.identity_provider_status.IdentityProviderStatus", ""
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    return out
