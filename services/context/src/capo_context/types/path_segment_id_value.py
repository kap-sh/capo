"""Generated from Smithy shape ``com.amazonaws.context#PathSegmentIdValue``."""

from typing import TypeAlias

r"""<p>The ID of a resource at a path level, such as a catalog, database, or table name, or a knowledge base or document ID. 1–1,024 characters. The ID cannot contain control characters (Unicode category Cc) or line or paragraph separators (U+2028 and U+2029), matching <code>^[^\p{Cc}\p{Zl}\p{Zp}]+$</code>. It can contain a normal space, a backtick, <code>%</code>, and other punctuation that AWS Glue permits in database and table names. A name that contains spaces matches a stored scope selector exactly.</p>"""
PathSegmentIdValue: TypeAlias = str
