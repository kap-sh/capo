"""Generated from Smithy shape ``com.amazonaws.context#GlueTableArn``."""

from typing import TypeAlias

"""<p>The fully qualified ARN of an AWS Glue table, in one of the following forms:</p> <ul> <li> <p> <code>arn:aws:glue:&lt;region&gt;:&lt;account&gt;:table/&lt;database&gt;/&lt;table&gt;</code> for the account's default catalog.</p> </li> <li> <p> <code>arn:aws:glue:&lt;region&gt;:&lt;account&gt;:table/s3tablescatalog/&lt;bucket&gt;/&lt;namespace&gt;/&lt;table&gt;</code> for an S3 Tables catalog.</p> </li> </ul> <p>Each segment can contain any characters except whitespace and <code>/</code>. AWS Context rejects any other form with ValidationException. Verify that the ARN uses one of these two forms.</p>"""
GlueTableArn: TypeAlias = str
