"""Generated from Smithy shape ``com.amazonaws.coda#ClientToken``."""

from typing import TypeAlias

"""<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and parameters, IAM CODA returns the original result. If you retry it with different parameters, the request fails with <code>ValidationException</code>. If the original request is still in progress, the request fails with <code>ConflictException</code>.</p>"""
ClientToken: TypeAlias = str
