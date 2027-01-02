"""Generated from Smithy shape ``com.amazonaws.emrserverless#Configuration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.configuration_list
    import capo_emr_serverless.types.sensitive_properties_map
    import capo_emr_serverless.types.string1024


class Configuration(TypedDict, closed=True):
    classification: "capo_emr_serverless.types.string1024.String1024"
    """<p>The classification within a configuration.</p>"""
    properties: NotRequired[
        "capo_emr_serverless.types.sensitive_properties_map.SensitivePropertiesMap"
    ]
    """<p>A set of properties specified within a configuration classification.</p>"""
    configurations: NotRequired[
        "capo_emr_serverless.types.configuration_list.ConfigurationList"
    ]
    """<p>A list of additional configurations to apply within a configuration object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Configuration) -> dict:
    out: dict = {}
    out["classification"] = value["classification"]
    if "properties" in value:
        import capo_emr_serverless.types.sensitive_properties_map

        out["properties"] = (
            capo_emr_serverless.types.sensitive_properties_map._serialize_json(
                value["properties"]
            )
        )
    if "configurations" in value:
        import capo_emr_serverless.types.configuration_list

        out["configurations"] = (
            capo_emr_serverless.types.configuration_list._serialize_json(
                value["configurations"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Configuration:
    out: Configuration = {}  # type: ignore[typeddict-item]
    if data.get("classification") is not None:
        out["classification"] = data["classification"]
    else:
        out["classification"] = ""
    if data.get("properties") is not None:
        import capo_emr_serverless.types.sensitive_properties_map

        out["properties"] = (
            capo_emr_serverless.types.sensitive_properties_map._deserialize_json(
                data["properties"]
            )
        )
    if data.get("configurations") is not None:
        import capo_emr_serverless.types.configuration_list

        out["configurations"] = (
            capo_emr_serverless.types.configuration_list._deserialize_json(
                data["configurations"]
            )
        )
    return out


def _redact_sensitive(value: Configuration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        out["properties"] = "*** Sensitive Data Redacted ***"
    if "configurations" in value:
        import capo_emr_serverless.types.configuration_list

        out["configurations"] = (
            capo_emr_serverless.types.configuration_list._redact_sensitive(
                value["configurations"]
            )
        )
    return out
