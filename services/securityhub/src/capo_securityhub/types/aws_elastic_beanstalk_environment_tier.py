"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticBeanstalkEnvironmentTier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsElasticBeanstalkEnvironmentTier(TypedDict, closed=True):
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the environment tier. Valid values are <code>WebServer</code> or <code>Worker</code>.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of environment tier. Valid values are <code>Standard</code> or <code>SQS/HTTP</code>.</p>"""
    version: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The version of the environment tier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticBeanstalkEnvironmentTier) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "type" in value:
        out["Type"] = value["type"]
    if "version" in value:
        out["Version"] = value["version"]
    return out


def _deserialize_json(data: dict) -> AwsElasticBeanstalkEnvironmentTier:
    out: AwsElasticBeanstalkEnvironmentTier = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
