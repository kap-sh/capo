"""Generated from Smithy shape ``com.amazonaws.rekognition#CompareFacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.compare_faces_match_list
    import capo_rekognition.types.compare_faces_unmatch_list
    import capo_rekognition.types.compared_source_image_face
    import capo_rekognition.types.orientation_correction


class CompareFacesResponse(TypedDict, closed=True):
    source_image_face: NotRequired[
        "capo_rekognition.types.compared_source_image_face.ComparedSourceImageFace"
    ]
    """<p>The face in the source image that was used for comparison.</p>"""
    face_matches: NotRequired[
        "capo_rekognition.types.compare_faces_match_list.CompareFacesMatchList"
    ]
    """<p>An array of faces in the target image that match the source image face. Each <code>CompareFacesMatch</code> object provides the bounding box, the confidence level that the bounding box contains a face, and the similarity score for the face in the bounding box and the face in the source image.</p>"""
    unmatched_faces: NotRequired[
        "capo_rekognition.types.compare_faces_unmatch_list.CompareFacesUnmatchList"
    ]
    """<p>An array of faces in the target image that did not match the source image face.</p>"""
    source_image_orientation_correction: NotRequired[
        "capo_rekognition.types.orientation_correction.OrientationCorrection"
    ]
    """<p>The value of <code>SourceImageOrientationCorrection</code> is always null.</p> <p>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.</p> <p>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. </p>"""
    target_image_orientation_correction: NotRequired[
        "capo_rekognition.types.orientation_correction.OrientationCorrection"
    ]
    """<p>The value of <code>TargetImageOrientationCorrection</code> is always null.</p> <p>If the input image is in .jpeg format, it might contain exchangeable image file format (Exif) metadata that includes the image's orientation. Amazon Rekognition uses this orientation information to perform image correction. The bounding box coordinates are translated to represent object locations after the orientation information in the Exif metadata is used to correct the image orientation. Images in .png format don't contain Exif metadata.</p> <p>Amazon Rekognition doesn’t perform image correction for images in .png format and .jpeg images without orientation information in the image Exif metadata. The bounding box coordinates aren't translated and represent the object locations before the image is rotated. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CompareFacesResponse:
    out: CompareFacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SourceImageFace") is not None:
        import capo_rekognition.types.compared_source_image_face

        out["source_image_face"] = (
            capo_rekognition.types.compared_source_image_face._deserialize_aws_json_1_1(
                data["SourceImageFace"]
            )
        )
    if data.get("FaceMatches") is not None:
        import capo_rekognition.types.compare_faces_match_list

        out["face_matches"] = (
            capo_rekognition.types.compare_faces_match_list._deserialize_aws_json_1_1(
                data["FaceMatches"]
            )
        )
    if data.get("UnmatchedFaces") is not None:
        import capo_rekognition.types.compare_faces_unmatch_list

        out["unmatched_faces"] = (
            capo_rekognition.types.compare_faces_unmatch_list._deserialize_aws_json_1_1(
                data["UnmatchedFaces"]
            )
        )
    if data.get("SourceImageOrientationCorrection") is not None:
        import capo_rekognition.types.orientation_correction

        out["source_image_orientation_correction"] = (
            capo_rekognition.types.orientation_correction._deserialize_aws_json_1_1(
                data["SourceImageOrientationCorrection"]
            )
        )
    if data.get("TargetImageOrientationCorrection") is not None:
        import capo_rekognition.types.orientation_correction

        out["target_image_orientation_correction"] = (
            capo_rekognition.types.orientation_correction._deserialize_aws_json_1_1(
                data["TargetImageOrientationCorrection"]
            )
        )
    return out
