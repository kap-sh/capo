"""Generated from Smithy shape ``com.amazonaws.apiportal#RuleFilterValue``."""

from typing import TypeAlias

"""Bounded by the longest matchable attribute, apiSignature.path. No whitespace: none of the matchable attributes (ARN, hostname, method, path, port, account) contain any. Per-key formats (METHOD, PORT, ACCOUNT) are enforced in ProductValidator.validateRuleFilterValue, since one pattern cannot express them for a value shared by every key."""
RuleFilterValue: TypeAlias = str
