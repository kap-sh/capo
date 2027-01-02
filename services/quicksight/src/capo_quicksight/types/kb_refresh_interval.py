"""Generated from Smithy shape ``com.amazonaws.quicksight#KbRefreshInterval``."""

from typing import Literal, TypeAlias, cast

"""<p>The interval at which a knowledge base refresh schedule runs. Valid values include:</p> <ul> <li> <p> <code>DAILY</code> – The refresh runs once each day.</p> </li> <li> <p> <code>WEEKLY</code> – The refresh runs once each week.</p> </li> <li> <p> <code>MONTHLY</code> – The refresh runs once each month.</p> </li> <li> <p> <code>HOURLY</code> – The refresh runs once each hour. Available only if your account is enabled for hourly refresh. Otherwise, the request fails with an <code>InvalidParameterValueException</code>.</p> </li> </ul>"""
KbRefreshInterval: TypeAlias = Literal[
    "DAILY",
    "WEEKLY",
    "MONTHLY",
    "HOURLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KbRefreshInterval) -> str:
    return value


def _deserialize_json(data: str) -> KbRefreshInterval:
    return cast(KbRefreshInterval, data)
