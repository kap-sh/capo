"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ProviderName``."""

from typing import TypeAlias

"""The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse."""
ProviderName: TypeAlias = str
