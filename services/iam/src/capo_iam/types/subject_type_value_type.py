"""Generated from Smithy shape ``com.amazonaws.iam#subjectTypeValueType``."""

from typing import TypeAlias

"""<p>Contains a static subject type value for a trusted identity propagation context provider, such as <code>user</code> or <code>workload</code>. The value can be from 0 to 128 characters in length. An empty value indicates that no static subject type is set.</p>"""
subjectTypeValueType: TypeAlias = str
