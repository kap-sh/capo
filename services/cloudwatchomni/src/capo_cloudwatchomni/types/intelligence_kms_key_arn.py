"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceKmsKeyArn``."""

from typing import TypeAlias

"""Constrained KMS key ARN string matching the format arn:aws:kms:<region>:<account>:key/<key-id>, where <key-id> is a key ID such as 1234abcd-12ab-34cd-56ef-1234567890ab, or a multi-Region key ID such as mrk-1234abcd12ab34cd56ef1234567890ab. Aliases are not accepted."""
IntelligenceKmsKeyArn: TypeAlias = str
