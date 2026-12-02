"""Generated from Smithy shape ``com.amazonaws.appmonetization#IdentifierField``."""

from typing import TypeAlias

"""Name of an event property key referenced by a metric filter or aggregation (filter field, functionField, groupBy). Lowercase snake_case, 1-64 characters: letters, digits, and underscores only, starting with a letter. Unlike PropertyKey, dots are not allowed, so a metric can't reference a property whose key contains a dot."""
IdentifierField: TypeAlias = str
