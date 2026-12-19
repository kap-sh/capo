"""Generated from Smithy shape ``com.amazonaws.connectcases#IdentifierType``."""

from typing import TypeAlias

"""<p>Specifies how the service reads the resource identifiers in the request path. <code>ID</code>, the default, reads them as IDs. <code>NAME</code> reads them as names, or as the reference ID for a case. The domain ID and the related item ID are always read as IDs.</p>"""
IdentifierType: TypeAlias = str
