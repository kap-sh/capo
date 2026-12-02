"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ApiKey``."""

from typing import TypeAlias

"""An API key a credential provider presents to a third party. Write-only on the control plane: supply it when creating or updating a provider and the service stores it in AWS Secrets Manager, where reads return only the ARN of the secret holding it."""
ApiKey: TypeAlias = str
