"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#RequestedTermConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_agreement.errors import SerializationError
from capo_marketplace_agreement.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration
    import capo_marketplace_agreement.types.renewal_term_configuration
    import capo_marketplace_agreement.types.variable_payment_term_configuration


class RequestedTermConfigurationConfigurableUpfrontPricingTermConfigurationMember(
    TypedDict, closed=True
):
    configurableUpfrontPricingTermConfiguration: "capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration.ConfigurableUpfrontPricingTermConfiguration"


class RequestedTermConfigurationRenewalTermConfigurationMember(TypedDict, closed=True):
    renewalTermConfiguration: "capo_marketplace_agreement.types.renewal_term_configuration.RenewalTermConfiguration"


class RequestedTermConfigurationVariablePaymentTermConfigurationMember(
    TypedDict, closed=True
):
    variablePaymentTermConfiguration: "capo_marketplace_agreement.types.variable_payment_term_configuration.VariablePaymentTermConfiguration"


RequestedTermConfiguration: TypeAlias = (
    RequestedTermConfigurationConfigurableUpfrontPricingTermConfigurationMember
    | RequestedTermConfigurationRenewalTermConfigurationMember
    | RequestedTermConfigurationVariablePaymentTermConfigurationMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RequestedTermConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RequestedTermConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "configurableUpfrontPricingTermConfiguration" in value:
        import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration

        return {
            "configurableUpfrontPricingTermConfiguration": capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration._serialize_aws_json_1_0(
                value["configurableUpfrontPricingTermConfiguration"]
            )
        }
    elif "renewalTermConfiguration" in value:
        import capo_marketplace_agreement.types.renewal_term_configuration

        return {
            "renewalTermConfiguration": capo_marketplace_agreement.types.renewal_term_configuration._serialize_aws_json_1_0(
                value["renewalTermConfiguration"]
            )
        }
    elif "variablePaymentTermConfiguration" in value:
        import capo_marketplace_agreement.types.variable_payment_term_configuration

        return {
            "variablePaymentTermConfiguration": capo_marketplace_agreement.types.variable_payment_term_configuration._serialize_aws_json_1_0(
                value["variablePaymentTermConfiguration"]
            )
        }
    else:
        raise SerializationError("RequestedTermConfiguration: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RequestedTermConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RequestedTermConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "configurableUpfrontPricingTermConfiguration" in value:
        import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration

        return {
            "configurableUpfrontPricingTermConfiguration": capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration._serialize_cbor(
                value["configurableUpfrontPricingTermConfiguration"]
            )
        }
    elif "renewalTermConfiguration" in value:
        import capo_marketplace_agreement.types.renewal_term_configuration

        return {
            "renewalTermConfiguration": capo_marketplace_agreement.types.renewal_term_configuration._serialize_cbor(
                value["renewalTermConfiguration"]
            )
        }
    elif "variablePaymentTermConfiguration" in value:
        import capo_marketplace_agreement.types.variable_payment_term_configuration

        return {
            "variablePaymentTermConfiguration": capo_marketplace_agreement.types.variable_payment_term_configuration._serialize_cbor(
                value["variablePaymentTermConfiguration"]
            )
        }
    else:
        raise SerializationError("RequestedTermConfiguration: no variant present")
