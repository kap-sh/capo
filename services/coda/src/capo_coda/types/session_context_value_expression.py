"""Generated from Smithy shape ``com.amazonaws.coda#SessionContextValueExpression``."""

from typing import TypeAlias

"""<p>An IAM policy variable expression that combines literal text and references. IAM CODA resolves the references from the calling principal on each request. A reference is <code>${&lt;variable&gt;}</code> or <code>${&lt;variable&gt;, '&lt;default&gt;'}</code>; the default is used when the variable has no value. The variables are <code>aws:PrincipalTag/&lt;tag-key&gt;</code>, <code>aws:PrincipalArn</code>, <code>aws:userid</code>, <code>aws:PrincipalAccount</code>, and <code>aws:PrincipalOrgID</code>. Variable names are not case sensitive. Literal text and defaults use the STS tag-value character set.</p> <p>Examples: <code>${aws:PrincipalTag/team}</code>, <code>${aws:PrincipalTag/team, 'none'}</code>, <code>${aws:PrincipalAccount}/${aws:userid}</code>, and the literal <code>engineering</code> </p>"""
SessionContextValueExpression: TypeAlias = str
