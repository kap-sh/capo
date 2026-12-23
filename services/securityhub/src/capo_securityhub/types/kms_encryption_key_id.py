"""Generated from Smithy shape ``com.amazonaws.securityhub#KmsEncryptionKeyId``."""

from typing import TypeAlias

"""<p>A customer managed key in Key Management Service (KMS). Specify one of the following:</p> <ul> <li> <p>The key ID, for example <code>1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The key ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The alias name, for example <code>alias/ExampleAlias</code> </p> </li> <li> <p>The alias ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:alias/ExampleAlias</code> </p> </li> </ul>"""
KmsEncryptionKeyId: TypeAlias = str
