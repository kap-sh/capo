"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SetImageStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.deprecation_period_days
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.image_status
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class SetImageStatusRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the image. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository that contains the image.</p>"""
    repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the repository. You can set the image status only in a <code>PREMIUM</code> repository.</p>"""
    image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier"
    """<p>The image ID of the image to set the status for. If you specify a tag, the tag is resolved to the digest of the image that it currently points to, and the status is set on that image.</p>"""
    status: "capo_ecr_public.types.image_status.ImageStatus"
    """<p>The status to set on the image. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code>: Cancels a pending deletion. You can do this only before the scheduled deletion time.</p> </li> <li> <p> <code>DEPRECATED</code>: Schedules the image for deletion after the deprecation period.</p> </li> </ul> <p>After the scheduled deletion time, you can't change the status of the image.</p> <p>If the image is part of a manifest list, Amazon ECR requires that a manifest list is deleted before the images that it references. To deprecate an image that a manifest list references, deprecate the manifest list first, with a scheduled deletion time before the image's. You can't set a manifest list to <code>ACTIVE</code> while it references deprecated images. Requests that break these rules fail with <code>ValidationException</code>.</p>"""
    deprecation_period_days: NotRequired[
        "capo_ecr_public.types.deprecation_period_days.DeprecationPeriodDays"
    ]
    """<p>The number of days that Amazon ECR waits before it deletes the deprecated image. You can specify a value between 90 and 365. This parameter is required when you set <code>status</code> to <code>DEPRECATED</code>. Don't specify it when you set <code>status</code> to <code>ACTIVE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SetImageStatusRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.repository_type

    out["repositoryType"] = (
        capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
            value["repository_type"]
        )
    )
    import capo_ecr_public.types.image_identifier

    out["imageId"] = capo_ecr_public.types.image_identifier.serialize_aws_json_1_1(
        value["image_id"]
    )
    import capo_ecr_public.types.image_status

    out["status"] = capo_ecr_public.types.image_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "deprecation_period_days" in value:
        out["deprecationPeriodDays"] = value["deprecation_period_days"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SetImageStatusRequest:
    out: SetImageStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    else:
        import typing

        out["repository_type"] = typing.cast(
            "capo_ecr_public.types.repository_type.RepositoryType", ""
        )
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier.deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    else:
        raise DeserializationError("SetImageStatusRequest.image_id required")
    if data.get("status") is not None:
        import capo_ecr_public.types.image_status

        out["status"] = capo_ecr_public.types.image_status.deserialize_aws_json_1_1(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_ecr_public.types.image_status.ImageStatus", ""
        )
    if data.get("deprecationPeriodDays") is not None:
        out["deprecation_period_days"] = data["deprecationPeriodDays"]
    return out
