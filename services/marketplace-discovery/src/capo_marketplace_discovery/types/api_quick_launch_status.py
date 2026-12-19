"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiQuickLaunchStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether an API fulfillment option supports Quick Launch.</p> <dl> <dt>DISABLED</dt> <dd> <p>The Quick Launch experience is disabled.</p> </dd> <dt>ENABLED</dt> <dd> <p>The Quick Launch experience is enabled.</p> </dd> </dl>"""
ApiQuickLaunchStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiQuickLaunchStatus) -> str:
    return value


def deserialize_json(data: str) -> ApiQuickLaunchStatus:
    return cast(ApiQuickLaunchStatus, data)
