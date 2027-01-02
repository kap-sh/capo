"""Generated from Smithy shape ``com.amazonaws.s3control#CreateAccessPointForObjectLambdaResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.object_lambda_access_point_alias
    import capo_s3_control.types.object_lambda_access_point_arn


class CreateAccessPointForObjectLambdaResult(TypedDict, closed=True):
    object_lambda_access_point_arn: NotRequired[
        "capo_s3_control.types.object_lambda_access_point_arn.ObjectLambdaAccessPointArn"
    ]
    """<p>Specifies the ARN for the Object Lambda Access Point.</p>"""
    alias: NotRequired[
        "capo_s3_control.types.object_lambda_access_point_alias.ObjectLambdaAccessPointAlias"
    ]
    """<p>The alias of the Object Lambda Access Point.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateAccessPointForObjectLambdaResult:
    out: CreateAccessPointForObjectLambdaResult = {}  # type: ignore[typeddict-item]
    child_object_lambda_access_point_arn = el.find("ObjectLambdaAccessPointArn")
    if child_object_lambda_access_point_arn is not None:
        out["object_lambda_access_point_arn"] = str(
            child_object_lambda_access_point_arn.text or ""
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
