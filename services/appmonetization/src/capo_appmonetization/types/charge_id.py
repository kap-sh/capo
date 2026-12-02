"""Generated from Smithy shape ``com.amazonaws.appmonetization#ChargeId``."""

from typing import TypeAlias

"""A caller-chosen stable charge identifier, unique within one submission and used as the idempotency / replace key. Letters, digits and `.` `_` `:` `-` only, so a UUID or your own invoice-line id fits."""
ChargeId: TypeAlias = str
