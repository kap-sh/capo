"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskClientId``."""

from typing import TypeAlias

"""<p>Kafka producer client.id. A literal only; not a JSONata expression. Bounded to a reasonable identifier length; the broker rejects malformed values on connect.</p>"""
MskClientId: TypeAlias = str
