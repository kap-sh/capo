"""Generated from Smithy shape ``com.amazonaws.securitylake#CustomLogSourceResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.custom_log_source_attributes
    import capo_securitylake.types.custom_log_source_name
    import capo_securitylake.types.custom_log_source_provider
    import capo_securitylake.types.custom_log_source_version


class CustomLogSourceResource(TypedDict, closed=True):
    source_name: NotRequired[
        "capo_securitylake.types.custom_log_source_name.CustomLogSourceName"
    ]
    """<p>The name for a third-party custom source. This must be a Regionally unique value.</p>"""
    source_version: NotRequired[
        "capo_securitylake.types.custom_log_source_version.CustomLogSourceVersion"
    ]
    """<p>The version for a third-party custom source. This must be a Regionally unique value.</p>"""
    provider: NotRequired[
        "capo_securitylake.types.custom_log_source_provider.CustomLogSourceProvider"
    ]
    """<p>The details of the log provider for a third-party custom source.</p>"""
    attributes: NotRequired[
        "capo_securitylake.types.custom_log_source_attributes.CustomLogSourceAttributes"
    ]
    """<p>The attributes of a third-party custom source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomLogSourceResource) -> dict:
    out: dict = {}
    if "source_name" in value:
        out["sourceName"] = value["source_name"]
    if "source_version" in value:
        out["sourceVersion"] = value["source_version"]
    if "provider" in value:
        import capo_securitylake.types.custom_log_source_provider

        out["provider"] = (
            capo_securitylake.types.custom_log_source_provider._serialize_json(
                value["provider"]
            )
        )
    if "attributes" in value:
        import capo_securitylake.types.custom_log_source_attributes

        out["attributes"] = (
            capo_securitylake.types.custom_log_source_attributes._serialize_json(
                value["attributes"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CustomLogSourceResource:
    out: CustomLogSourceResource = {}  # type: ignore[typeddict-item]
    if data.get("sourceName") is not None:
        out["source_name"] = data["sourceName"]
    if data.get("sourceVersion") is not None:
        out["source_version"] = data["sourceVersion"]
    if data.get("provider") is not None:
        import capo_securitylake.types.custom_log_source_provider

        out["provider"] = (
            capo_securitylake.types.custom_log_source_provider._deserialize_json(
                data["provider"]
            )
        )
    if data.get("attributes") is not None:
        import capo_securitylake.types.custom_log_source_attributes

        out["attributes"] = (
            capo_securitylake.types.custom_log_source_attributes._deserialize_json(
                data["attributes"]
            )
        )
    return out
