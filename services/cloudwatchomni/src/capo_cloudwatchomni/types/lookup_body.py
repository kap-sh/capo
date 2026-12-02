"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LookupBody``."""

from typing import TypeAlias

"""CSV content of a lookup table. The first record is the header and supplies the column names; every column is stored as a string. The bound is the largest CSV the backend accepts, whether written directly or assembled from a query's results, so it bounds what GetLookupData returns as well."""
LookupBody: TypeAlias = str
