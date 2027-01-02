"""Generated from Smithy shape ``com.amazonaws.s3control#GetAccessPointForObjectLambdaResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.creation_date
    import capo_s3_control.types.object_lambda_access_point_alias
    import capo_s3_control.types.object_lambda_access_point_name
    import capo_s3_control.types.public_access_block_configuration


class GetAccessPointForObjectLambdaResult(TypedDict, closed=True):
    name: NotRequired[
        "capo_s3_control.types.object_lambda_access_point_name.ObjectLambdaAccessPointName"
    ]
    """<p>The name of the Object Lambda Access Point.</p>"""
    public_access_block_configuration: NotRequired[
        "capo_s3_control.types.public_access_block_configuration.PublicAccessBlockConfiguration"
    ]
    """<p>Configuration to block all public access. This setting is turned on and can not be edited. </p>"""
    creation_date: NotRequired["capo_s3_control.types.creation_date.CreationDate"]
    """<p>The date and time when the specified Object Lambda Access Point was created.</p>"""
    alias: NotRequired[
        "capo_s3_control.types.object_lambda_access_point_alias.ObjectLambdaAccessPointAlias"
    ]
    """<p>The alias of the Object Lambda Access Point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetAccessPointForObjectLambdaResult:
    out: GetAccessPointForObjectLambdaResult = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    child_public_access_block_configuration = el.find("PublicAccessBlockConfiguration")
    if child_public_access_block_configuration is not None:
        import capo_s3_control.types.public_access_block_configuration

        out["public_access_block_configuration"] = (
            capo_s3_control.types.public_access_block_configuration._deserialize_xml(
                child_public_access_block_configuration
            )
        )
    child_creation_date = el.find("CreationDate")
    if child_creation_date is not None:
        import capo_s3_control.types.creation_date

        out["creation_date"] = capo_s3_control.types.creation_date._deserialize_xml(
            child_creation_date
        )
    child_alias = el.find("Alias")
    if child_alias is not None:
        import capo_s3_control.types.object_lambda_access_point_alias

        out["alias"] = (
            capo_s3_control.types.object_lambda_access_point_alias._deserialize_xml(
                child_alias
            )
        )
    return out
