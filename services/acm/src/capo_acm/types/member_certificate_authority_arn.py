"""Generated from Smithy shape ``com.amazonaws.acm#MemberCertificateAuthorityArn``."""

from typing import TypeAlias

"""The ARN of an AWS Private Certificate Authority (AWS Private CA) certificate authority in a member account of the caller's organization, such as arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012. The Region and account in the ARN determine where the operation runs, so both must be present."""
MemberCertificateAuthorityArn: TypeAlias = str
