"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityTemplateFilterType``."""

from typing import TypeAlias

"""<p>Contains the filter expression of the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityTemplates.html">ListWorkloadIdentityTemplates</a> operation.</p> <p>The only supported attribute is <code>service_principal</code> and the only supported filter type is <code>=</code>, so an expression reads <code>service_principal = "eks.amazonaws.com"</code>. If you omit the filter, the list is not filtered. A filter that is present but blank is rejected.</p>"""
workloadIdentityTemplateFilterType: TypeAlias = str
