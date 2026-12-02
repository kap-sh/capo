"""Generated from Smithy shape ``com.amazonaws.appmonetization#SessionDurationSeconds``."""

from typing import TypeAlias

"""Caller-supplied hosted-session lifetime, in seconds, counted from the create call (for example, your app's own sign-in session length). Optional. Absent: the service default (at most 24 hours). Valid range: 1 to 86400 (24 hours); a larger value is rejected with a ValidationException rather than reduced."""
SessionDurationSeconds: TypeAlias = int
