"""Generated from Smithy shape ``com.amazonaws.rtbfabric#LockToken``."""

from typing import TypeAlias

"""<p>A concurrency precondition that you read from GetLink. It's opaque, so pass it back unchanged. It has no time limit. It goes stale only when a change to the link is accepted, by any operation, including a call made with this token. Until then, reads return the same token, so a failed call leaves it valid. A token is valid only for the link that it was read from.</p>"""
LockToken: TypeAlias = str
