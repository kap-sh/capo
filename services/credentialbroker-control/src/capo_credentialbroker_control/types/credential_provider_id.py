"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderId``."""

from typing import TypeAlias

"""Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN."""
CredentialProviderId: TypeAlias = str
