"""Generated from Smithy shape ``com.amazonaws.s3control#CreateMultiRegionAccessPointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.create_multi_region_access_point_input
    import capo_s3_control.types.multi_region_access_point_client_token


class CreateMultiRegionAccessPointRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID for the owner of the Multi-Region Access Point. The owner of the Multi-Region Access Point also must own the underlying buckets.</p>"""
    client_token: "capo_s3_control.types.multi_region_access_point_client_token.MultiRegionAccessPointClientToken"
    """<p>An idempotency token used to identify the request and guarantee that requests are unique.</p>"""
    details: "capo_s3_control.types.create_multi_region_access_point_input.CreateMultiRegionAccessPointInput"
    """<p>A container element containing details about the Multi-Region Access Point.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateMultiRegionAccessPointRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "ClientToken").text = str(value["client_token"])
    import capo_s3_control.types.create_multi_region_access_point_input

    capo_s3_control.types.create_multi_region_access_point_input._serialize_xml(
        value["details"], el, "Details"
    )
