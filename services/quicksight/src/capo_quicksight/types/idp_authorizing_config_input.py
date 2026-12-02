"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.idc_trusted_token_issuer_config
    import capo_quicksight.types.idp_authorizing_configuration_detail_input
    import capo_quicksight.types.idp_authorizing_type


class IdpAuthorizingConfigInput(TypedDict, closed=True):
    idp_authorizing_type: (
        "capo_quicksight.types.idp_authorizing_type.IdpAuthorizingType"
    )
    """<p>How users of the access control application are authenticated.</p>"""
    idp_authorizing_configuration_detail_input: NotRequired[
        "capo_quicksight.types.idp_authorizing_configuration_detail_input.IdpAuthorizingConfigurationDetailInput"
    ]
    """<p>The details of the external IdP configuration. This is present when the <code>IdpAuthorizingType</code> is <code>EXTERNAL_IDP_PUBLIC_AUTH_CODE</code> or <code>EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE</code>.</p>"""
    idc_trusted_token_issuer_configuration: NotRequired[
        "capo_quicksight.types.idc_trusted_token_issuer_config.IdcTrustedTokenIssuerConfig"
    ]
    """<p>A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created.</p> <p>This is required when the application uses an external IdP and its namespace uses IAM Identity Center.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IdpAuthorizingConfigInput) -> dict:
    out: dict = {}
    import capo_quicksight.types.idp_authorizing_type

    out["IdpAuthorizingType"] = (
        capo_quicksight.types.idp_authorizing_type.serialize_json(
            value["idp_authorizing_type"]
        )
    )
    if "idp_authorizing_configuration_detail_input" in value:
        import capo_quicksight.types.idp_authorizing_configuration_detail_input

        out["IdpAuthorizingConfigurationDetailInput"] = (
            capo_quicksight.types.idp_authorizing_configuration_detail_input.serialize_json(
                value["idp_authorizing_configuration_detail_input"]
            )
        )
    if "idc_trusted_token_issuer_configuration" in value:
        import capo_quicksight.types.idc_trusted_token_issuer_config

        out["IdcTrustedTokenIssuerConfiguration"] = (
            capo_quicksight.types.idc_trusted_token_issuer_config.serialize_json(
                value["idc_trusted_token_issuer_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> IdpAuthorizingConfigInput:
    out: IdpAuthorizingConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("IdpAuthorizingType") is not None:
        import capo_quicksight.types.idp_authorizing_type

        out["idp_authorizing_type"] = (
            capo_quicksight.types.idp_authorizing_type.deserialize_json(
                data["IdpAuthorizingType"]
            )
        )
    else:
        import typing

        out["idp_authorizing_type"] = typing.cast(
            "capo_quicksight.types.idp_authorizing_type.IdpAuthorizingType", ""
        )
    if data.get("IdpAuthorizingConfigurationDetailInput") is not None:
        import capo_quicksight.types.idp_authorizing_configuration_detail_input

        out["idp_authorizing_configuration_detail_input"] = (
            capo_quicksight.types.idp_authorizing_configuration_detail_input.deserialize_json(
                data["IdpAuthorizingConfigurationDetailInput"]
            )
        )
    if data.get("IdcTrustedTokenIssuerConfiguration") is not None:
        import capo_quicksight.types.idc_trusted_token_issuer_config

        out["idc_trusted_token_issuer_configuration"] = (
            capo_quicksight.types.idc_trusted_token_issuer_config.deserialize_json(
                data["IdcTrustedTokenIssuerConfiguration"]
            )
        )
    return out
