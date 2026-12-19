"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PartnerAuthorizationReference``."""

from typing import TypeAlias

"""<p>The payment provider's authorization reference, such as the Stripe PaymentIntent ID, the PayPal authorization ID, or the Amazon Pay charge ID. It is created at authorization and used to capture or cancel the payment intent.</p>"""
PartnerAuthorizationReference: TypeAlias = str
