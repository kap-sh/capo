"""Generated from Smithy shape ``com.amazonaws.directoryservice#ConnectDirectoryRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.connect_password
    import capo_directory_service.types.description
    import capo_directory_service.types.directory_connect_settings
    import capo_directory_service.types.directory_name
    import capo_directory_service.types.directory_short_name
    import capo_directory_service.types.directory_size
    import capo_directory_service.types.network_type
    import capo_directory_service.types.tags


class ConnectDirectoryRequest(TypedDict, closed=True):
    name: "capo_directory_service.types.directory_name.DirectoryName"
    """<p>The fully qualified name of your self-managed directory, such as <code>corp.example.com</code>.</p>"""
    short_name: NotRequired[
        "capo_directory_service.types.directory_short_name.DirectoryShortName"
    ]
    """<p>The NetBIOS name of your self-managed directory, such as <code>CORP</code>.</p>"""
    password: "capo_directory_service.types.connect_password.ConnectPassword"
    """<p>The password for your self-managed user account.</p>"""
    description: NotRequired["capo_directory_service.types.description.Description"]
    """<p>A description for the directory.</p>"""
    size: "capo_directory_service.types.directory_size.DirectorySize"
    """<p>The size of the directory.</p>"""
    connect_settings: "capo_directory_service.types.directory_connect_settings.DirectoryConnectSettings"
    """<p>A <a>DirectoryConnectSettings</a> object that contains additional information for the operation.</p>"""
    tags: NotRequired["capo_directory_service.types.tags.Tags"]
    """<p>The tags to be assigned to AD Connector.</p>"""
    network_type: NotRequired["capo_directory_service.types.network_type.NetworkType"]
    """<p>The network type for your directory. The default value is <code>IPv4</code> or <code>IPv6</code> based on the provided subnet capabilities.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectDirectoryRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "short_name" in value:
        out["ShortName"] = value["short_name"]
    out["Password"] = value["password"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_directory_service.types.directory_size

    out["Size"] = capo_directory_service.types.directory_size._serialize_aws_json_1_1(
        value["size"]
    )
    import capo_directory_service.types.directory_connect_settings

    out["ConnectSettings"] = (
        capo_directory_service.types.directory_connect_settings._serialize_aws_json_1_1(
            value["connect_settings"]
        )
    )
    if "tags" in value:
        import capo_directory_service.types.tags

        out["Tags"] = capo_directory_service.types.tags._serialize_aws_json_1_1(
            value["tags"]
        )
    if "network_type" in value:
        import capo_directory_service.types.network_type

        out["NetworkType"] = (
            capo_directory_service.types.network_type._serialize_aws_json_1_1(
                value["network_type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectDirectoryRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "short_name" in value:
        out["ShortName"] = value["short_name"]
    out["Password"] = value["password"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_directory_service.types.directory_size

    out["Size"] = capo_directory_service.types.directory_size._serialize_cbor(
        value["size"]
    )
    import capo_directory_service.types.directory_connect_settings

    out["ConnectSettings"] = (
        capo_directory_service.types.directory_connect_settings._serialize_cbor(
            value["connect_settings"]
        )
    )
    if "tags" in value:
        import capo_directory_service.types.tags

        out["Tags"] = capo_directory_service.types.tags._serialize_cbor(value["tags"])
    if "network_type" in value:
        import capo_directory_service.types.network_type

        out["NetworkType"] = capo_directory_service.types.network_type._serialize_cbor(
            value["network_type"]
        )
    return out


def _redact_sensitive(value: ConnectDirectoryRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
