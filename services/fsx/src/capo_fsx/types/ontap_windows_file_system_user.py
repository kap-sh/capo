"""Generated from Smithy shape ``com.amazonaws.fsx#OntapWindowsFileSystemUser``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.ontap_file_system_user_name


class OntapWindowsFileSystemUser(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.ontap_file_system_user_name.OntapFileSystemUserName"
    ]
    """<p>The name of the Windows user. The name can be up to 256 characters long and supports Active Directory users.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OntapWindowsFileSystemUser) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> OntapWindowsFileSystemUser:
    out: OntapWindowsFileSystemUser = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
