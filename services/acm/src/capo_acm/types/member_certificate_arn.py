"""Generated from Smithy shape ``com.amazonaws.acm#MemberCertificateArn``."""

from typing import TypeAlias

"""The ARN of an ACM certificate in a member account of the caller's organization, such as arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222. The Region and account in the ARN determine where the operation runs, so both must be present."""
MemberCertificateArn: TypeAlias = str
