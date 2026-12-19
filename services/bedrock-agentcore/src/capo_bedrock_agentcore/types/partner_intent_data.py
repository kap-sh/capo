"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#PartnerIntentData``."""

from typing import TypeAlias

"""<p>Data from the payment provider, as a JSON document, that your checkout page uses to show the provider's payment experience. It can contain a secret for the buyer's browser, such as a Stripe PaymentIntent client secret, so don't log it.</p>"""
PartnerIntentData: TypeAlias = object
