"""Generated from Smithy shape ``com.amazonaws.elasticache#ParameterNameValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class ParameterNameValue(TypedDict, closed=True):
    parameter_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the parameter.</p>"""
    parameter_value: NotRequired["capo_elasticache.types.string.String"]
    """<p>The value of the parameter.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ParameterNameValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "parameter_name" in value:
        pairs.append((f"{key_prefix}ParameterName", str(value["parameter_name"])))
    if "parameter_value" in value:
        pairs.append((f"{key_prefix}ParameterValue", str(value["parameter_value"])))
