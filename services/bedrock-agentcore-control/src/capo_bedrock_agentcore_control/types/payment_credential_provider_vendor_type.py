"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PaymentCredentialProviderVendorType``."""

from typing import Literal, TypeAlias, cast

"""<p>Supported vendor types for payment providers using non-standard auth protocols.</p>"""
PaymentCredentialProviderVendorType: TypeAlias = Literal[
    "CoinbaseCDP",
    "StripePrivy",
    "Stripe",
    "PayPal",
    "AmazonPay",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PaymentCredentialProviderVendorType) -> str:
    return value


def _deserialize_json(data: str) -> PaymentCredentialProviderVendorType:
    return cast(PaymentCredentialProviderVendorType, data)
