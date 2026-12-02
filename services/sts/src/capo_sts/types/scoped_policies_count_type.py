"""Generated from Smithy shape ``com.amazonaws.sts#scopedPoliciesCountType``."""

from typing import TypeAlias

"""The number of GetScopedCredentials scope-down policies present on the resulting session — the scoped credentials returned by this call. This is the caller's existing GetScopedCredentials scope-down count plus the one this request appends when it supplies a Policy. Only scope-down policies that originated from GetScopedCredentials are counted; scope-downs applied by other flows are excluded. A GetScopedCredentials request that supplies only a DurationSeconds (no Policy) adds no scope-down policy, so this value matches the caller's existing count."""
scopedPoliciesCountType: TypeAlias = int
