"""Generated from Smithy shape ``com.amazonaws.appmonetization#InvoiceLogo``."""

import base64
from typing import TypeAlias

"""Raw PNG or JPEG bytes of the logo printed on the seller's invoices, up to 100 KiB."""
InvoiceLogo: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: InvoiceLogo) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> InvoiceLogo:
    return base64.b64decode(data)
