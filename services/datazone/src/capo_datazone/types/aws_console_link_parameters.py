"""Generated from Smithy shape ``com.amazonaws.datazone#AwsConsoleLinkParameters``."""

from typing_extensions import NotRequired, TypedDict


class AwsConsoleLinkParameters(TypedDict, closed=True):
    uri: NotRequired["str"]
    """<p>The URI of the console link specified as part of the environment action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsConsoleLinkParameters) -> dict:
    out: dict = {}
    if "uri" in value:
        out["uri"] = value["uri"]
    return out


def _deserialize_json(data: dict) -> AwsConsoleLinkParameters:
    out: AwsConsoleLinkParameters = {}  # type: ignore[typeddict-item]
    if data.get("uri") is not None:
        out["uri"] = data["uri"]
    return out
