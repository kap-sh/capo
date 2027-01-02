"""Generated from Smithy shape ``com.amazonaws.mq#DescribeConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class DescribeConfigurationRequest(TypedDict, closed=True):
    configuration_id: "capo_mq.types.__string.__string"
    """<p>The unique ID that Amazon MQ generates for the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeConfigurationRequest) -> dict:
    out: dict = {}
    return out
