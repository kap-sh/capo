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
def serialize_json(value: DescribeConfigurationRevisionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeConfigurationRevisionRequest:
    out: DescribeConfigurationRevisionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationId") is not None:
        out["configuration_id"] = data["ConfigurationId"]
    else:
        out["configuration_id"] = ""
    if data.get("ConfigurationRevision") is not None:
        out["configuration_revision"] = data["ConfigurationRevision"]
    else:
        out["configuration_revision"] = ""
    return out
