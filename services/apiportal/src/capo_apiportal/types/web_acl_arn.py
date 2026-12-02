"""Generated from Smithy shape ``com.amazonaws.apiportal#WebAclArn``."""

from typing import TypeAlias

"""ARN of the WebACL that produced the event. Carried on the event detail so GetManagedApiEvent can fetch the event's full detail; scope and region are derived from it."""
WebAclArn: TypeAlias = str
