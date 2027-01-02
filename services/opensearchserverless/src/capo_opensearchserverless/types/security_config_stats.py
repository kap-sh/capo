"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityConfigStats``."""

from typing_extensions import NotRequired, TypedDict


class SecurityConfigStats(TypedDict, closed=True):
    saml_config_count: NotRequired["int"]
    """<p>The number of security configurations in the current account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SecurityConfigStats:
    out: SecurityConfigStats = {}  # type: ignore[typeddict-item]
    if data.get("SamlConfigCount") is not None:
        out["saml_config_count"] = data["SamlConfigCount"]
    return out
