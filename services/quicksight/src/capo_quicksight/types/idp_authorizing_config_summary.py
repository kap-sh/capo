"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.idc_trusted_token_issuer_config
    import capo_quicksight.types.idp_authorizing_configuration_summary_detail
    import capo_quicksight.types.idp_authorizing_type


class IdpAuthorizingConfigSummary(TypedDict, closed=True):
    idp_authorizing_type: (
        "capo_quicksight.types.idp_authorizing_type.IdpAuthorizingType"
    )
    """<p>How users of the access control application are authenticated.</p>"""
    idp_authorizing_configuration_summary_detail: NotRequired[
        "capo_quicksight.types.idp_authorizing_configuration_summary_detail.IdpAuthorizingConfigurationSummaryDetail"
    ]
    """<p>The details of the external IdP configuration. This is present when the <code>IdpAuthorizingType</code> is <code>EXTERNAL_IDP_PUBLIC_AUTH_CODE</code> or <code>EXTERNAL_IDP_CONFIDENTIAL_AUTH_CODE</code>.</p>"""
    idc_trusted_token_issuer_configuration: NotRequired[
        "capo_quicksight.types.idc_trusted_token_issuer_config.IdcTrustedTokenIssuerConfig"
    ]
    """<p>A trusted token issuer configuration. When you provide it, Quick Sight authenticates the user with the external IdP and then exchanges the token with IAM Identity Center through the specified trusted token issuer. You can't change it after the application is created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdpAuthorizingConfigSummary:
    out: IdpAuthorizingConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("IdpAuthorizingType") is not None:
        import capo_quicksight.types.idp_authorizing_type

        out["idp_authorizing_type"] = (
            capo_quicksight.types.idp_authorizing_type._deserialize_json(
                data["IdpAuthorizingType"]
            )
        )
    else:
        import typing

        out["idp_authorizing_type"] = typing.cast(
            "capo_quicksight.types.idp_authorizing_type.IdpAuthorizingType", ""
        )
    if data.get("IdpAuthorizingConfigurationSummaryDetail") is not None:
        import capo_quicksight.types.idp_authorizing_configuration_summary_detail

        out["idp_authorizing_configuration_summary_detail"] = (
            capo_quicksight.types.idp_authorizing_configuration_summary_detail._deserialize_json(
                data["IdpAuthorizingConfigurationSummaryDetail"]
            )
        )
    if data.get("IdcTrustedTokenIssuerConfiguration") is not None:
        import capo_quicksight.types.idc_trusted_token_issuer_config

        out["idc_trusted_token_issuer_configuration"] = (
            capo_quicksight.types.idc_trusted_token_issuer_config._deserialize_json(
                data["IdcTrustedTokenIssuerConfiguration"]
            )
        )
    return out
