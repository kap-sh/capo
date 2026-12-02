"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#StripePublishableKeyType``."""

from typing import TypeAlias

"""Stripe publishable key (pk_live_* or pk_test_*). Not @sensitive: a publishable key is public by Stripe's design and is sent to browsers to initialize the Payment Element."""
StripePublishableKeyType: TypeAlias = str
