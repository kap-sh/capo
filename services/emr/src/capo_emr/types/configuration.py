"""Generated from Smithy shape ``com.amazonaws.emr#Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.configuration_list
    import capo_emr.types.string
    import capo_emr.types.string_map


class Configuration(TypedDict, closed=True):
    classification: NotRequired["capo_emr.types.string.String"]
    """<p>The classification within a configuration.</p>"""
    configurations: NotRequired["capo_emr.types.configuration_list.ConfigurationList"]
    """<p>A list of additional configurations to apply within a configuration object.</p>"""
    properties: NotRequired["capo_emr.types.string_map.StringMap"]
    """<p>A set of properties specified within a configuration classification.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Configuration) -> dict:
    out: dict = {}
    if "classification" in value:
        out["Classification"] = value["classification"]
    if "configurations" in value:
        import capo_emr.types.configuration_list

        out["Configurations"] = (
            capo_emr.types.configuration_list._serialize_aws_json_1_1(
                value["configurations"]
            )
        )
    if "properties" in value:
        import capo_emr.types.string_map

        out["Properties"] = capo_emr.types.string_map._serialize_aws_json_1_1(
            value["properties"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Configuration:
    out: Configuration = {}  # type: ignore[typeddict-item]
    if data.get("Classification") is not None:
        out["classification"] = data["Classification"]
    if data.get("Configurations") is not None:
        import capo_emr.types.configuration_list

        out["configurations"] = (
            capo_emr.types.configuration_list._deserialize_aws_json_1_1(
                data["Configurations"]
            )
        )
    if data.get("Properties") is not None:
        import capo_emr.types.string_map

        out["properties"] = capo_emr.types.string_map._deserialize_aws_json_1_1(
            data["Properties"]
        )
    return out
