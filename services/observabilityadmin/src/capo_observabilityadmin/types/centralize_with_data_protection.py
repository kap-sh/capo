"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CentralizeWithDataProtection``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the data protection setting that a rule applies to the log events that it centralizes. If you don't specify a value, the rule centralizes the original log events. The following values are supported:</p> <ul> <li> <p> <code>ENABLED</code> – The rule centralizes masked log events.</p> </li> <li> <p> <code>DISABLED</code> – The rule centralizes the original log events.</p> </li> </ul>"""
CentralizeWithDataProtection: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CentralizeWithDataProtection) -> str:
    return value


def _deserialize_json(data: str) -> CentralizeWithDataProtection:
    return cast(CentralizeWithDataProtection, data)
