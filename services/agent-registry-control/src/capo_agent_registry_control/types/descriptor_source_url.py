"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DescriptorSourceUrl``."""

from typing import TypeAlias

"""<p>The URL of a descriptor source, up to 2,048 characters, that starts with <code>https://</code> or <code>s3://</code>. The registry accepts <code>s3://</code> URLs only for agent skill sources, and its discovery operations never return them.</p>"""
DescriptorSourceUrl: TypeAlias = str
