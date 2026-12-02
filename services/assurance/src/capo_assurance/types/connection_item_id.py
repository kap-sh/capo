"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionItemId``."""

from typing import TypeAlias

"""<p>An ID for a location in the content of a connection. <code>ListConnectionItems</code> returns it. To list the items inside a location, pass its ID as <code>parentId</code>.</p> <p>Don't parse the ID. Its format depends on the provider and can change.</p>"""
ConnectionItemId: TypeAlias = str
