"""Generated from Smithy shape ``com.amazonaws.securityhub#OcsfFindingIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class OcsfFindingIdentifier(TypedDict, closed=True):
    cloud_account_uid: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Finding cloud.account.uid, which is a unique identifier in the Amazon Web Services account..</p>"""
    finding_info_uid: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Finding finding_info.uid, which is a unique identifier for the finding from the finding provider.</p>"""
    metadata_product_uid: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Finding metadata.product.uid, which is a unique identifier for the product.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OcsfFindingIdentifier) -> dict:
    out: dict = {}
    if "cloud_account_uid" in value:
        out["CloudAccountUid"] = value["cloud_account_uid"]
    if "finding_info_uid" in value:
        out["FindingInfoUid"] = value["finding_info_uid"]
    if "metadata_product_uid" in value:
        out["MetadataProductUid"] = value["metadata_product_uid"]
    return out


def _deserialize_json(data: dict) -> OcsfFindingIdentifier:
    out: OcsfFindingIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("CloudAccountUid") is not None:
        out["cloud_account_uid"] = data["CloudAccountUid"]
    if data.get("FindingInfoUid") is not None:
        out["finding_info_uid"] = data["FindingInfoUid"]
    if data.get("MetadataProductUid") is not None:
        out["metadata_product_uid"] = data["MetadataProductUid"]
    return out
