"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#SearchFilterExpression``."""

from typing import TypeAlias

"""SearchPublicRecords' `filters`: an object of field → `{operator: value}`, or one `$and`/`$or` key holding an array of such objects. A document because a value is a string or an array depending on the operator."""
SearchFilterExpression: TypeAlias = object
