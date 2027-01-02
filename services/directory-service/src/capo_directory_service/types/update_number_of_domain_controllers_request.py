"""Generated from Smithy shape ``com.amazonaws.directoryservice#UpdateNumberOfDomainControllersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.desired_number_of_domain_controllers
    import capo_directory_service.types.directory_id


class UpdateNumberOfDomainControllersRequest(TypedDict, closed=True):
    directory_id: "capo_directory_service.types.directory_id.DirectoryId"
    """<p>Identifier of the directory to which the domain controllers will be added or removed.</p>"""
    desired_number: "capo_directory_service.types.desired_number_of_domain_controllers.DesiredNumberOfDomainControllers"
    """<p>The number of domain controllers desired in the directory.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateNumberOfDomainControllersRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    out["DesiredNumber"] = value["desired_number"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateNumberOfDomainControllersRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    out["DesiredNumber"] = value["desired_number"]
    return out
