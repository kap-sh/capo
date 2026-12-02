"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#EventSourceName``."""

from typing import TypeAlias

"""<p>EventSource name. First character alphanumeric; the rest may add '.', '-', '_'. Names may not begin with the reserved "aws." prefix. The grammar matches the ARN local-name segment in EventSourceArn (event-sourcev2/&lt;type&gt;/&lt;name&gt;/&lt;id&gt;), mirroring EventBusName, so a name the ARN cannot represent cannot be created.</p>"""
EventSourceName: TypeAlias = str
