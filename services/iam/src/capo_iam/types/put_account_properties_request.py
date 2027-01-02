"""Generated from Smithy shape ``com.amazonaws.iam#PutAccountPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.account_properties_map_type


class PutAccountPropertiesRequest(TypedDict, closed=True):
    properties: "capo_iam.types.account_properties_map_type.accountPropertiesMapType"
    """<p>A map of property key-value pairs to set. All keys must belong to the same namespace.</p> <p>Each key uses the format <code>Namespace/PropertyName</code>. The key must contain exactly one <code>/</code> separating the namespace from the property name, and cannot start or end with <code>/</code>.</p> <p>The service validates each value based on the property key's expected type. For example, boolean properties expect <code>true</code> or <code>false</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PutAccountPropertiesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_iam.types.account_properties_map_type

    capo_iam.types.account_properties_map_type._serialize_query(
        value["properties"], pairs, f"{key_prefix}Properties"
    )
