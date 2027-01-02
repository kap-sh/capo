"""Generated from Smithy shape ``com.amazonaws.directoryservice#CreateMicrosoftADRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.description
    import capo_directory_service.types.directory_edition
    import capo_directory_service.types.directory_name
    import capo_directory_service.types.directory_short_name
    import capo_directory_service.types.directory_vpc_settings
    import capo_directory_service.types.network_type
    import capo_directory_service.types.password
    import capo_directory_service.types.tags


class CreateMicrosoftADRequest(TypedDict, closed=True):
    name: "capo_directory_service.types.directory_name.DirectoryName"
    """<p>The fully qualified domain name for the Managed Microsoft AD directory, such as <code>corp.example.com</code>. This name will resolve inside your VPC only. It does not need to be publicly resolvable.</p>"""
    short_name: NotRequired[
        "capo_directory_service.types.directory_short_name.DirectoryShortName"
    ]
    """<p>The NetBIOS name for your domain, such as <code>CORP</code>. If you don't specify a NetBIOS name, it will default to the first part of your directory DNS. For example, <code>CORP</code> for the directory DNS <code>corp.example.com</code>. </p>"""
    password: "capo_directory_service.types.password.Password"
    """<p>The password for the default administrative user named <code>Admin</code>.</p> <p>If you need to change the password for the administrator account, you can use the <a>ResetUserPassword</a> API call.</p>"""
    description: NotRequired["capo_directory_service.types.description.Description"]
    """<p>A description for the directory. This label will appear on the Amazon Web Services console <code>Directory Details</code> page after the directory is created.</p>"""
    vpc_settings: (
        "capo_directory_service.types.directory_vpc_settings.DirectoryVpcSettings"
    )
    """<p>Contains VPC information for the <a>CreateDirectory</a> or <a>CreateMicrosoftAD</a> operation.</p>"""
    edition: NotRequired[
        "capo_directory_service.types.directory_edition.DirectoryEdition"
    ]
    """<p>Managed Microsoft AD is available in two editions: <code>Standard</code> and <code>Enterprise</code>. <code>Enterprise</code> is the default.</p>"""
    tags: NotRequired["capo_directory_service.types.tags.Tags"]
    """<p>The tags to be assigned to the Managed Microsoft AD directory.</p>"""
    network_type: NotRequired["capo_directory_service.types.network_type.NetworkType"]
    """<p> The network type for your domain. The default value is <code>IPv4</code> or <code>IPv6</code> based on the provided subnet capabilities.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateMicrosoftADRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "short_name" in value:
        out["ShortName"] = value["short_name"]
    out["Password"] = value["password"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_directory_service.types.directory_vpc_settings

    out["VpcSettings"] = (
        capo_directory_service.types.directory_vpc_settings._serialize_aws_json_1_1(
            value["vpc_settings"]
        )
    )
    if "edition" in value:
        import capo_directory_service.types.directory_edition

        out["Edition"] = (
            capo_directory_service.types.directory_edition._serialize_aws_json_1_1(
                value["edition"]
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
def _serialize_cbor(value: CreateMicrosoftADRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "short_name" in value:
        out["ShortName"] = value["short_name"]
    out["Password"] = value["password"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_directory_service.types.directory_vpc_settings

    out["VpcSettings"] = (
        capo_directory_service.types.directory_vpc_settings._serialize_cbor(
            value["vpc_settings"]
        )
    )
    if "edition" in value:
        import capo_directory_service.types.directory_edition

        out["Edition"] = capo_directory_service.types.directory_edition._serialize_cbor(
            value["edition"]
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


def _redact_sensitive(value: CreateMicrosoftADRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
