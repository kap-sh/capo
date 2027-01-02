"""Generated from Smithy shape ``com.amazonaws.bedrock#CustomModelDataSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.model_package_arn_data_source


class CustomModelDataSourceModelPackageArnDataSourceMember(TypedDict, closed=True):
    modelPackageArnDataSource: (
        "capo_bedrock.types.model_package_arn_data_source.ModelPackageArnDataSource"
    )


CustomModelDataSource: TypeAlias = (
    CustomModelDataSourceModelPackageArnDataSourceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomModelDataSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomModelDataSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "modelPackageArnDataSource" in value:
        import capo_bedrock.types.model_package_arn_data_source

        return {
            "modelPackageArnDataSource": capo_bedrock.types.model_package_arn_data_source._serialize_json(
                value["modelPackageArnDataSource"]
            )
        }
    else:
        raise SerializationError("CustomModelDataSource: no variant present")
