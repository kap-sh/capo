"""Generated from Smithy shape ``com.amazonaws.context#ClientToken``."""

from typing import TypeAlias

r"""<p>A client idempotency token of printable ASCII only (<code>\x21</code>–<code>\x7E</code>: no spaces, no control characters), 1–64 characters long. It is optional on create operations, so the AWS SDKs can generate it automatically and reuse it on retries.</p>"""
ClientToken: TypeAlias = str
