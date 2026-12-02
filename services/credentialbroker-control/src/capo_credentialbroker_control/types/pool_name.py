"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#PoolName``."""

from typing import TypeAlias

"""The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse."""
PoolName: TypeAlias = str
