"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CredentialProviderArn``."""

from typing import TypeAlias

"""Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier."""
CredentialProviderArn: TypeAlias = str
