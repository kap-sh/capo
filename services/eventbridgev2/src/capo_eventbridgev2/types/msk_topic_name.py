"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskTopicName``."""

from typing import TypeAlias

"""<p>Name of a Kafka topic. Accepts a literal or a JSONata expression (e.g. "{% $events.data.region %}") resolved once per delivered event. A literal, and every resolved value, must be a valid Kafka topic name: 1-249 characters of [A-Za-z0-9._-], other than "." and "..".</p>"""
MskTopicName: TypeAlias = str
