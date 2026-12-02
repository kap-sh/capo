"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SemanticVersionSelector``."""

from typing import TypeAlias

"""A version selector that supports wildcards. Use 'x' in the minor or patch position to match any value within that range (e.g. '1.x.x' matches all versions with a major version of 1)."""
SemanticVersionSelector: TypeAlias = str
