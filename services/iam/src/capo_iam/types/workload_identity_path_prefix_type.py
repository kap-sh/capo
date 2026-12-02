"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityPathPrefixType``."""

from typing import TypeAlias

"""<p>Contains the namespace segments between a workload identity provider's naming root and the leaf of a rendered workload identifier.</p> <p>The value is segments only, with no leading slash, no trailing slash and no empty segment, for example <code>analytics/jobs</code>. No segment can be exactly <code>.</code> or <code>..</code>, because a rendered identifier must not carry a relative path modifier.</p>"""
WorkloadIdentityPathPrefixType: TypeAlias = str
