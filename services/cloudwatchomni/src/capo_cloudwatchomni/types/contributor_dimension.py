"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ContributorDimension``."""

from typing import TypeAlias

"""The dimension a contributor is a value of: "tool", "errorClass", "statusCode" or "model". Open-ended — a detector measuring a new dimension adds a value without a model change, so treat an unrecognized value as opaque rather than failing."""
ContributorDimension: TypeAlias = str
