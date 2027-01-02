"""Generated from Smithy shape ``com.amazonaws.continuum#Signal``."""

from typing import Literal, TypeAlias, cast

"""<p>The package attribute that a condition tests. MALICIOUS is used only by service-managed policies and is rejected in customer-managed policies.</p>"""
Signal: TypeAlias = Literal[
    "PACKAGE_IDENTITY",
    "INSPECTOR_SEVERITY",
    "KEV",
    "MALICIOUS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Signal) -> str:
    return value


def _deserialize_json(data: str) -> Signal:
    return cast(Signal, data)
