"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#KmsKeyIdentifier``."""

from typing import TypeAlias

"""<p>Identifier of the AWS KMS customer managed key used to encrypt events: a key ID, key ARN, alias name, or alias ARN. When absent, events are encrypted with an AWS owned key.</p>"""
KmsKeyIdentifier: TypeAlias = str
