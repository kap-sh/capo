"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#PolicyAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.attribute_name
    import capo_elastic_load_balancing.types.attribute_value


class PolicyAttribute(TypedDict, closed=True):
    attribute_name: NotRequired[
        "capo_elastic_load_balancing.types.attribute_name.AttributeName"
    ]
    """<p>The name of the attribute.</p>"""
    attribute_value: NotRequired[
        "capo_elastic_load_balancing.types.attribute_value.AttributeValue"
    ]
    """<p>The value of the attribute.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PolicyAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "attribute_name" in value:
        pairs.append((f"{key_prefix}AttributeName", str(value["attribute_name"])))
    if "attribute_value" in value:
        pairs.append((f"{key_prefix}AttributeValue", str(value["attribute_value"])))
