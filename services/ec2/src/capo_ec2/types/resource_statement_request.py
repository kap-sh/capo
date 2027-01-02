"""Generated from Smithy shape ``com.amazonaws.ec2#ResourceStatementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.value_string_list


class ResourceStatementRequest(TypedDict, closed=True):
    resources: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The resources.</p>"""
    resource_types: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The resource types.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResourceStatementRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resources" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["resources"], pairs, f"{key_prefix}Resource"
        )
    if "resource_types" in value:
        import capo_ec2.types.value_string_list

        capo_ec2.types.value_string_list._serialize_ec2_query(
            value["resource_types"], pairs, f"{key_prefix}ResourceType"
        )
