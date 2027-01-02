"""Generated from Smithy shape ``com.amazonaws.mq#DescribeConfigurationRevisionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class DescribeConfigurationRevisionRequest(TypedDict, closed=True):
    configuration_id: "capo_mq.types.__string.__string"
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""
    configuration_revision: "capo_mq.types.__string.__string"
    """<p>The revision of the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeConfigurationRevisionRequest) -> dict:
    out: dict = {}
    return out
