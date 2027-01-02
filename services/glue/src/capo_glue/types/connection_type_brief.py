"""Generated from Smithy shape ``com.amazonaws.glue#ConnectionTypeBrief``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.capabilities
    import capo_glue.types.connection_type
    import capo_glue.types.connection_type_variant_list
    import capo_glue.types.description
    import capo_glue.types.display_name
    import capo_glue.types.list_of_string
    import capo_glue.types.url_string
    import capo_glue.types.vendor


class ConnectionTypeBrief(TypedDict, closed=True):
    connection_type: NotRequired["capo_glue.types.connection_type.ConnectionType"]
    """<p>The name of the connection type.</p>"""
    display_name: NotRequired["capo_glue.types.display_name.DisplayName"]
    """<p>The human-readable name for the connection type that is displayed in the Glue console.</p>"""
    vendor: NotRequired["capo_glue.types.vendor.Vendor"]
    """<p>The name of the vendor or provider that created or maintains this connection type.</p>"""
    description: NotRequired["capo_glue.types.description.Description"]
    """<p>A description of the connection type.</p>"""
    categories: NotRequired["capo_glue.types.list_of_string.ListOfString"]
    """<p>A list of categories that this connection type belongs to. Categories help users filter and find appropriate connection types based on their use cases.</p>"""
    capabilities: NotRequired["capo_glue.types.capabilities.Capabilities"]
    """<p>The supported authentication types, data interface types (compute environments), and data operations of the connector.</p>"""
    logo_url: NotRequired["capo_glue.types.url_string.UrlString"]
    """<p>The URL of the logo associated with a connection type.</p>"""
    connection_type_variants: NotRequired[
        "capo_glue.types.connection_type_variant_list.ConnectionTypeVariantList"
    ]
    """<p>A list of variants available for this connection type. Different variants may provide specialized configurations for specific use cases or implementations of the same general connection type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConnectionTypeBrief:
    out: ConnectionTypeBrief = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionType") is not None:
        import capo_glue.types.connection_type

        out["connection_type"] = (
            capo_glue.types.connection_type._deserialize_aws_json_1_1(
                data["ConnectionType"]
            )
        )
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("Vendor") is not None:
        out["vendor"] = data["Vendor"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Categories") is not None:
        import capo_glue.types.list_of_string

        out["categories"] = capo_glue.types.list_of_string._deserialize_aws_json_1_1(
            data["Categories"]
        )
    if data.get("Capabilities") is not None:
        import capo_glue.types.capabilities

        out["capabilities"] = capo_glue.types.capabilities._deserialize_aws_json_1_1(
            data["Capabilities"]
        )
    if data.get("LogoUrl") is not None:
        out["logo_url"] = data["LogoUrl"]
    if data.get("ConnectionTypeVariants") is not None:
        import capo_glue.types.connection_type_variant_list

        out["connection_type_variants"] = (
            capo_glue.types.connection_type_variant_list._deserialize_aws_json_1_1(
                data["ConnectionTypeVariants"]
            )
        )
    return out
